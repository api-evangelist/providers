---
access_model:
  confidence: low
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.lyon.so/
- group: other
  href: https://artifacts.apis.io/lyon/hosts/lyon-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lyon-hosts.yml
- group: other
  href: https://artifacts.apis.io/lyon/vendors/lyon-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lyon-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lyon/security/lyon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lyon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lyon/security/lyon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lyon.so
- group: operate
  title: ''
  type: Contact
  url: https://lyon.so/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lyon.so/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lyon.so/terms
created: '2026-12-23'
description: Lyon (Lyon AI, Inc.) is a San Francisco company, backed by Y Combinator, that builds event foundation models for financial institutions, turning their own event and profile data into embeddings that feed downstream predictions such as credit risk, fraud, recommendations, churn and income. Training and inference are deployed inside the customer's own cloud (AWS, GCP or Azure) with complete data isolation, and the company publishes a security Trust Center citing SOC 2, GDPR and LGPD. No public developer API or documentation is published on its site.
image: https://lyon.so/og.png
layout: provider
modified: '2026-12-23'
name: Lyon
nav: Providers
network: true
overview: Lyon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Foundation Models, Financial Services, and Fraud Prevention.
plans:
- name: Lyon Plans Pricing
  plan_count: 0
  slug: lyon-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Lyon Rate Limits
  slug: lyon-rate-limits
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 17.9
      score: 14.3
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lyon Domain Security
  slug: lyon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lyon Trust Center
  slug: lyon-trust-center
  summary_line: SOC 2, GDPR
slug: lyon
tags:
- Company
- Artificial Intelligence
- Foundation Models
- Financial Services
- Fraud Prevention
- Credit Risk
- Embeddings
website: https://lyon.so
---
