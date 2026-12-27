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
  href: https://artifacts.apis.io/biomeme/llms/biomeme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/biomeme-llms.txt
- group: auth
  href: https://artifacts.apis.io/biomeme/well-known/biomeme-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/biomeme-security.txt
- group: agent
  href: https://artifacts.apis.io/biomeme/well-known/biomeme-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/biomeme-well-known.yml
- group: other
  href: https://artifacts.apis.io/biomeme/hosts/biomeme-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biomeme-hosts.yml
- group: other
  href: https://artifacts.apis.io/biomeme/vendors/biomeme-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biomeme-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.biomeme.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biomeme.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://biomeme.com/about/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.biomeme.com/
- group: auth
  href: https://artifacts.apis.io/biomeme/security/biomeme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biomeme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://biomeme.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.biomeme.com
- group: company
  title: ''
  type: Blog
  url: https://blog.biomeme.com
- group: other
  href: https://artifacts.apis.io/biomeme/privacy/biomeme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biomeme-privacy-policy.yml
coverage:
  checked: '2026-09-28'
  detail: Developer portal renders HTML only, no machine‑readable OpenAPI or other contract found.
  evidence:
  - status: 200
    url: https://portal.biomeme.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-28'
description: Biomeme provides mobile CBRN biodefense and point‑of‑care molecular diagnostic solutions. Their platform enables rapid testing for infectious diseases, antimicrobial resistance, and health monitoring across military, public health, and research sectors. Biomeme’s products include handheld PCR devices, assay kits, and a cloud‑based data platform for real‑time results and analytics.
layout: provider
modified: '2026-09-28'
name: Biomeme
nav: Providers
network: true
overview: 'Biomeme is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagnostics, Biotechnology, Healthcare, and Molecular Testing.


  Biomeme''s developer surface includes support, documentation, engineering blog, and 11 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 13.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biomeme/biomeme-2026-10-11T102322.png
security:
- kind: domain-security
  name: Biomeme Domain Security
  slug: biomeme-domain-security
  summary_line: TLSv1.3 · DMARC
slug: biomeme
tags:
- Company
- Diagnostics
- Biotechnology
- Healthcare
- Molecular Testing
- CBRN
website: https://biomeme.com/
---
