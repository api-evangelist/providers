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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/biotia/hosts/biotia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biotia-hosts.yml
- group: other
  href: https://artifacts.apis.io/biotia/vendors/biotia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biotia-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://biotia.io/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.biotia.io/
- group: auth
  href: https://artifacts.apis.io/biotia/security/biotia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biotia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://biotia.io
- group: docs
  title: ''
  type: Documentation
  url: https://biotia.io/about
- group: operate
  title: ''
  type: Contact
  url: https://biotia.io/contact
- group: company
  title: ''
  type: Blog
  url: https://biotia.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biotia.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biotia.io/user-agreement
- group: commercial
  href: https://artifacts.apis.io/biotia/terms/biotia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biotia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biotia/privacy/biotia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biotia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/biotia/eligibility/biotia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biotia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/biotia/ai-preferences/biotia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/biotia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/biotia/data-license/biotia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/biotia-data-license.yml
coverage:
  checked: '2026-09-28'
  detail: The provider's documentation at https://portal.biotia.io/ contains no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://portal.biotia.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: Biotia is a health‑tech company focused on infectious disease diagnostics. It offers at‑home diagnostic tests and pathogen genomics software for patients, providers, and health systems, aiming to remove guesswork from infectious disease detection and treatment. The platform includes the Biotia‑ID urine test detecting 44+ urogenital pathogens and an antimicrobial resistance panel, as well as a suite of software tools for clinical decision support and research collaborations.
image: https://biotia.io/brand/biotia_open_graph_social_preview.jpg
layout: provider
modified: '2026-09-28'
name: Biotia
nav: Providers
network: true
overview: 'Biotia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health Tech, Diagnostics, Infectious Diseases, Biotechnology, and Company.


  Biotia''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.19
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biotia/biotia-2026-10-11T102338.png
security:
- kind: domain-security
  name: Biotia Domain Security
  slug: biotia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: biotia
tags:
- Health Tech
- Diagnostics
- Infectious Diseases
- Biotechnology
- Company
website: https://biotia.io
---
