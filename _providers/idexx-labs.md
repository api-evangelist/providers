---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Retrieve diagnostic results from IDEXX Reference Laboratories and IDEXX in-house analyzers (VetLab Station), including real-time test status updates and the full IDEXX diagnostic history for a patient
  name: IDEXX VetConnect PLUS Diagnostic Results API
  slug: idexx-labs-vetconnect-plus-results-api
- description: Submit electronic test requests (orders) from a practice management system to IDEXX Reference Laboratories and configure in-house analyzer runs, then track order status through VetConnect PLUS. Partne
  name: IDEXX VetConnect PLUS Diagnostic Orders API
  slug: idexx-labs-vetconnect-plus-orders-api
- description: The IDEXX Web PACS "API Partner" integration lets an imaging or practice management partner send diagnostic imaging requests and link captured DICOM studies (x-ray, ultrasound, CT, MR, IO) back to the
  name: IDEXX Web PACS Diagnostic Imaging API
  slug: idexx-labs-web-pacs-imaging-api
- description: Reference resources that underpin ordering and results - the IDEXX test and panel catalog, analyte/test codes, units, and reference ranges - used to map a partner's requests and result displays to IDE
  name: IDEXX VetConnect PLUS Reference Data API
  slug: idexx-labs-vetconnect-plus-reference-data-api
- description: OAuth 2.0-style authentication for IDEXX partner integrations. The developer.vetconnectplus.com portal is login-gated (the sign-in flow carries OAuth parameters), and Web PACS API Partner integrations
  name: IDEXX VetConnect PLUS Authentication
  slug: idexx-labs-vetconnect-plus-authentication
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://ir.idexx.com/news-events/press-releases
- group: company
  title: ''
  type: BlogRSS
  url: https://ir.idexx.com/news-events/press-releases/rss
- group: auth
  href: https://artifacts.apis.io/idexx-labs/security/idexx-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/idexx-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/idexx-labs/security/idexx-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idexx-labs-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/idexx-laboratories
- group: company
  title: ''
  type: Website
  url: https://www.idexx.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vetconnectplus.com/
- group: build
  title: ''
  type: SoftwareIntegrations
  url: https://software.idexx.com/integrations
- group: build
  title: ''
  type: IntegrationRequest
  url: https://www.idexx.com/en/veterinary/software-services/idexx-practice-management-software-integration-request-form/
created: '2026-07-05'
description: IDEXX Laboratories is a global leader in veterinary diagnostics, offering reference laboratory testing, in-house analyzers (IDEXX VetLab Station), diagnostic imaging (IDEXX Web PACS), and practice management software (Cornerstone, Neo, and ezyVet, which IDEXX acquired in 2021). IDEXX connects the practice to its diagnostic ecosystem through VetConnect PLUS - a diagnostic results and ordering platform - and through partner integration APIs for Web PACS imaging and reference/in-house lab results. These developer integrations are partner-gated - the developer portal at developer.vetconnectplus.com requires an authenticated login, and partner access is granted only after an approved IDEXX integration request. Web PACS API Partner integrations authenticate with OAuth 2.0-style credentials (Client ID, Client Secret, and Grant Type) issued by IDEXX customer support. IDEXX does not publish an open, unauthenticated API reference, OpenAPI description, or pricing; the logical APIs below
  are modeled from IDEXX's public product and integration pages, not from a public endpoint reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/idexx-labs.png
layout: provider
modified: '2026-10-06'
name: IDEXX
nav: Providers
network: true
overview: 'IDEXX is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Veterinary, Diagnostics, Reference Labs, Diagnostic Imaging, and Animal Health.


  IDEXX''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 12.1
      score: 6.4
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.29
  coverage:
    artifact_dirs: 6
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 71.4
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/idexx-labs/idexx-labs-2026-07-25T222026.png
security:
- kind: domain-security
  name: IDEXX Domain Security
  slug: idexx-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: IDEXX Trust Center
  slug: idexx-labs-trust-center
  summary_line: SOC 2, GDPR
slug: idexx-labs
tags:
- Veterinary
- Diagnostics
- Reference Labs
- Diagnostic Imaging
- Animal Health
- Healthcare
- VetConnect PLUS
- Web PACS
website: https://www.idexx.com
---
