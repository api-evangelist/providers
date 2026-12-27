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
- group: agent
  href: https://artifacts.apis.io/bbotx-com/llms/bbotx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bbotx-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bbotx-com/hosts/bbotx-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bbotx-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bbotx-com/vendors/bbotx-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bbotx-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bbotx.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.bbotx.com/support/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bbotx.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bbotx-com/security/bbotx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bbotx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bbotx.com
- group: commercial
  href: https://artifacts.apis.io/bbotx-com/terms/bbotx-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bbotx-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bbotx-com/privacy/bbotx-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bbotx-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bbotx-com/eligibility/bbotx-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bbotx-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bbotx-com/data-license/bbotx-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bbotx-com-data-license.yml
created: '2026-10-25'
description: BridgeBio Oncology Therapeutics (BBOT) is a clinical‑stage biotechnology company focused on precision oncology. It aims to redefine what’s possible in treating RAS‑dependent cancers by advancing drug discovery and development, leveraging innovative science to bring new therapies to patients.
image: https://bbotx.com/wp-content/uploads/BBOT-Tag_FullColor_RGB.png
layout: provider
modified: '2026-10-25'
name: BBOT
nav: Providers
network: true
overview: 'BBOT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Oncology, Biotechnology, Precision Medicine, Cancer, and RAS.


  BBOT''s developer surface includes support and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bbotx-com/bbotx-com-2026-11-03T121607.png
security:
- kind: domain-security
  name: BBOT Domain Security
  slug: bbotx-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bbotx-com
tags:
- Oncology
- Biotechnology
- Precision Medicine
- Cancer
- RAS
website: https://bbotx.com
---
