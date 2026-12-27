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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://valid8financial.com/
- group: auth
  href: https://artifacts.apis.io/valid8-financial/security/valid8-financial-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/valid8-financial-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://valid8financial.com/security-compliance
- group: auth
  href: https://artifacts.apis.io/valid8-financial/security/valid8-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valid8-financial-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/valid8-financial/llms/valid8-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valid8-financial-llms.txt
- group: agent
  href: https://artifacts.apis.io/valid8-financial/well-known/valid8-financial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/valid8-financial-well-known.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://valid8financial.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://valid8financial.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.valid8financial.com/resources
- group: start
  title: ''
  type: Login
  url: https://us.valid8.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Valid8-Financial
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/valid8-financial
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@valid8_financial
- group: company
  title: ''
  type: Careers
  url: https://valid8financial.com/about/careers
- group: operate
  title: ''
  type: Contact
  url: https://valid8financial.com/contact
- group: other
  href: https://artifacts.apis.io/valid8-financial/privacy/valid8-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/valid8-financial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/valid8-financial/compliance/valid8-financial-compliance.yml
  title: ''
  type: Attestations
  url: compliance/valid8-financial-compliance.yml
created: '2026-07-17'
description: VALID8 Financial is a Verified Financial Intelligence (VFI) platform founded in 2017 in Seattle that turns raw banking evidence and accounting records into reconciled, evidential-grade transaction data for forensic accountants, CPA firms, law firms, bankruptcy trustees, and government investigators. The AI-powered platform automates extraction and verification of financial evidence across use cases including forensic investigations, financial crime, expert witness support, transaction advisory, bankruptcy and restructuring, and family law. A Techstars portfolio company, VALID8 is SOC 2 Type II audited, HIPAA compliant, and GDPR aligned with a Vanta-hosted trust center, but does not currently publish a developer portal or public API documentation; customers sign in through regional portals (us/ca/eu/uk/aus.valid8.io).
image: https://cdn.prod.website-files.com/63053e3b38a04b6d6088acba/653af99e5450b02c892c9e7d_Valid8%20Logo%20-%20Navy.svg
layout: provider
modified: '2026-07-21'
name: VALID8 Financial
nav: Providers
network: true
overview: 'VALID8 Financial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Forensic Accounting, Fraud Investigation, and Legal Tech.


  VALID8 Financial''s developer surface includes support, engineering blog, YouTube channel, and 14 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/valid8-financial/valid8-financial-2026-09-02T165320.png
security:
- kind: domain-security
  name: VALID8 Financial Domain Security
  slug: valid8-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: VALID8 Financial Trust Center
  slug: valid8-financial-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: valid8-financial
tags:
- Company
- Financial Services
- Forensic Accounting
- Fraud Investigation
- Legal Tech
- Artificial Intelligence
- Evidence Management
website: https://valid8financial.com/
---
