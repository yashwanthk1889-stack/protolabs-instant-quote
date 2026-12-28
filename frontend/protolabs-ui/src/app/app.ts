
import { Component, ChangeDetectorRef } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { CommonModule } from '@angular/common';
import { finalize } from 'rxjs';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [FormsModule, CommonModule],
  templateUrl: './app.html',
  styleUrl: './app.css'
  
})
export class App {

  material = 'aluminium-6061';

  length = 50;
  width = 40;
  height = 20;
  quantity = 25;

  results: any = null;
  errorMessage = '';
  loading = false;

  constructor(
    private http: HttpClient,
    private cdr: ChangeDetectorRef
  ) {}

  getQuote(): void {

    this.results = null;
    this.errorMessage = '';

    // Validate input values
    if (
      this.length <= 0 ||
      this.width <= 0 ||
      this.height <= 0 ||
      this.quantity <= 0
    ) {
      this.errorMessage = 'Please enter valid dimensions and quantity.';
      return;
    }

    this.loading = true;

    const request = {
      material: this.material,
      quantity: this.quantity,
      dimensionsMm: {
        length: this.length,
        width: this.width,
        height: this.height
      }
    };

    this.http
      .post<any>(
        'http://127.0.0.1:8000/quote',
        request
      )
      .pipe(
        finalize(() => {
          this.loading = false;
          this.cdr.detectChanges();
        })
      )
      .subscribe({

        next: (response) => {
          this.results = response.prices;
          this.errorMessage = '';
          this.cdr.detectChanges();
        },

        error: (error) => {
          console.error('Quote API error:', error);

          this.errorMessage =
            error.error?.detail ||
            'Unable to calculate quote. Please try again.';

          this.cdr.detectChanges();
        }

      });
  }
}
