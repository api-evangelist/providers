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
  href: https://artifacts.apis.io/ardelyx/hosts/ardelyx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ardelyx-hosts.yml
- group: other
  href: https://artifacts.apis.io/ardelyx/vendors/ardelyx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ardelyx-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://ardelyx.com/about-us/leadership/
- group: auth
  href: https://artifacts.apis.io/ardelyx/security/ardelyx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ardelyx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ardelyx.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ardelyx.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ardelyx.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/ardelyx/terms/ardelyx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ardelyx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ardelyx/privacy/ardelyx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ardelyx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ardelyx/eligibility/ardelyx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ardelyx-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ardelyx/data-license/ardelyx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ardelyx-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract was found despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.ardelyx.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-25'
description: Ardelyx is a biopharmaceutical company focused on developing innovative therapies for patients with chronic kidney disease and related conditions. The company’s mission is to improve patient outcomes through science-driven drug development, addressing unmet needs in hyperphosphatemia, irritable bowel syndrome with constipation, and other renal-related disorders. Ardelyx leverages a robust pipeline of clinical trials and a commitment to patient-centric research, aiming to deliver safe and effective treatments that enhance quality of life.
layout: provider
modified: '2026-10-25'
name: Ardelyx
nav: Providers
network: true
overview: Ardelyx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biopharma, Healthcare, Clinical Trials, Kidney Disease, and Innovation.
random_paper: 1
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 10.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.82
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ardelyx/ardelyx-2026-11-03T121112.png
security:
- kind: domain-security
  name: Ardelyx Domain Security
  slug: ardelyx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ardelyx
tags:
- Biopharma
- Healthcare
- Clinical Trials
- Kidney Disease
- Innovation
website: https://ardelyx.com
---
