---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Deliver rich document interactions directly in the browser including PDF rendering, annotation, form filling, and signature collection.
  name: Nutrient Viewer API
  slug: viewer-api
- description: Headless cloud document workflow API for generation, conversion, extraction, OCR, and automation across PDFs and Office documents.
  name: Nutrient Processor API
  slug: processor-api
- description: Automate PDF accessibility through cloud-based auto-tagging and validation to support compliance with WCAG and PDF/UA standards.
  name: Nutrient Accessibility API
  slug: accessibility-api
- description: AI-powered document workflows including extraction, classification, and analysis built on top of the Nutrient document platform.
  name: Nutrient AI API
  slug: ai-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/nutrient-io/plans/nutrient-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nutrient-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nutrient-io/rate-limits/nutrient-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nutrient-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nutrient-io/finops/nutrient-io-finops.yml
  title: ''
  type: FinOps
  url: finops/nutrient-io-finops.yml
- group: auth
  href: https://artifacts.apis.io/nutrient-io/security/nutrient-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nutrient-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nutrient-io/security/nutrient-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nutrient-io-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pspdfkit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nutrient-sdk
- group: company
  title: ''
  type: Website
  url: https://www.nutrient.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.nutrient.io/api/
- group: docs
  title: ''
  type: Reference
  url: https://www.nutrient.io/api/reference/public/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.nutrient.io/guides/dws-processor/getting-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nutrient.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.nutrient.io/blog/
- group: start
  title: ''
  type: Signup
  url: https://dashboard.nutrient.io/sign_up
- group: start
  title: ''
  type: Login
  url: https://dashboard.nutrient.io/sign_in
- group: operate
  title: ''
  type: Support
  url: https://www.nutrient.io/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nutrient.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nutrient.io/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nutrient.io/legal/privacy/
- group: build
  title: ''
  type: Integrations
  url: https://www.nutrient.io/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://www.nutrient.io/llms.txt
- group: other
  href: https://artifacts.apis.io/nutrient-io/privacy/nutrient-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nutrient-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nutrient-io/compliance/nutrient-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nutrient-io-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.nutrient.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://nutrient.io/.well-known/agent-skills/index.json
created: '2025-02-08'
description: Nutrient (formerly PSPDFKit) provides a powerful and secure document processing platform via Document Web Services (DWS). Fast and easy integration enables instant generation, conversion, modification, and digital signing of PDF documents, plus accessibility tagging and AI-powered document workflows.
finops:
- has_sources: false
  method: generated
  name: Nutrient.io Finops
  primary_unit: request
  service_category: API
  slug: nutrient-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nutrient-io.png
layout: provider
modified: '2026-04-28'
name: Nutrient.io
nav: Providers
network: true
overview: 'Nutrient.io is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Documents, PDF, Document Processing, E-Signature, and Accessibility.


  Nutrient.io''s developer surface includes documentation, getting-started guide, pricing, engineering blog, signup flow, support, and 19 more developer resources.'
plans:
- name: Nutrient.io Plans Pricing
  plan_count: 3
  slug: nutrient-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Nutrient.io Rate Limits
  slug: nutrient-io-rate-limits
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 28.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.56
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 69.6
    operational_transparency: 23.8
  previous_composite: 27.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nutrient-io/nutrient-io-2026-06-20T190530.png
security:
- kind: domain-security
  name: Nutrient.io Domain Security
  slug: nutrient-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nutrient.io Trust Center
  slug: nutrient-io-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: nutrient-io
tags:
- Documents
- PDF
- Document Processing
- E-Signature
- Accessibility
- OCR
website: https://www.nutrient.io
---
