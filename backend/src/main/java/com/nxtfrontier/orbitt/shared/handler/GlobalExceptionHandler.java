package com.nxtfrontier.orbitt.shared.handler;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ControllerAdvice;
import org.springframework.web.bind.annotation.ExceptionHandler;

@ControllerAdvice
public class GlobalExceptionHandler {
    @ExceptionHandler(BusinessRuleException.class)
    public ResponseEntity<ApiResponse<Void>> handleBusiness(BusinessRuleException ex) {
        return ResponseEntity.badRequest().body(ApiResponse.error(ex.getErrorCode() + ": " + ex.getMessage()));
    }
    @ExceptionHandler(Exception.class)
    public ResponseEntity<ApiResponse<Void>> handleAll(Exception ex) {
        return ResponseEntity.internalServerError().body(ApiResponse.error("INTERNAL_ERROR: " + ex.getMessage()));
    }
}
