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
- group: auth
  href: https://artifacts.apis.io/initial-therapeutics/security/initial-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/initial-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://initialtx.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://initialtx.com/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://initialtx.com/privacy-policy.html
- group: agent
  href: https://artifacts.apis.io/initial-therapeutics/llms/initial-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/initial-therapeutics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/initial-therapeutics/terms/initial-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/initial-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/initial-therapeutics/privacy/initial-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/initial-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/initial-therapeutics/eligibility/initial-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/initial-therapeutics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/initial-therapeutics/ai-preferences/initial-therapeutics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/initial-therapeutics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/initial-therapeutics/data-license/initial-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/initial-therapeutics-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: Initial Therapeutics is a preclinical small-molecule drug-discovery company whose entire web presence is a five-page marketing site on shared SiteGround hosting, where every contract path (/openapi.json, /graphql, /llms.txt, /.well-known/*) returns the identical site-wide HTTP 202 robot-challenge body that a deliberately bogus path returns, and api./docs./developer.initialtx.com are wildcard DNS onto SiteGround's default vhost (403, certificate CN=gvam1148.siteground.biz) — there is no API here to gate, to read, or to hide.
  evidence:
  - status: 202
    url: https://initialtx.com/openapi.json
  - status: 202
    url: https://initialtx.com/.well-known/agent-card.json
  - status: 403
    url: https://api.initialtx.com/openapi.json
  - status: 404
    url: https://pypi.org/pypi/initialtx/json
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: 'Initial Therapeutics, Inc. is a preclinical-stage biotechnology company in South San Francisco, California, discovering and developing a new class of small-molecule medicines designed to halt pathogenic protein formation in its earliest stages. Its proprietary STOPS platform — Selective Termination of Protein Synthesis — intercepts the translation of a target protein inside the exit tunnel of the ribosome, recognizing the nascent primary linear sequence rather than a fully folded three-dimensional structure, an approach the company positions as starkly differentiated from targeted protein degradation and from interventions that can only act on proteins after they are fully formed. The company launched publicly on May 1, 2023 with a $75 million Series A from Apple Tree Partners, was co-founded with academic scientists Jamie H. D. Cate (UC Berkeley), Brian Paegel (UC Irvine) and Kevan Shokat (UCSF/UC Berkeley), and builds on ribosome biochemistry, proteomics, medicinal chemistry,
  DNA-encoded library technology and chemical genetics, with early programs aimed at oncology targets long considered undruggable. Initial Therapeutics is a therapeutics discovery company, not a software vendor: it publishes a small marketing website and no public API, SDK, developer portal or machine-readable contract of any kind.'
layout: provider
modified: '2026-08-23'
name: Initial Therapeutics
nav: Providers
network: true
overview: Initial Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Drug Discovery, and Small Molecule.
random_paper: 8
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 8.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/initial-therapeutics/initial-therapeutics-2026-09-02T145853.png
security:
- kind: domain-security
  name: Initial Therapeutics Domain Security
  slug: initial-therapeutics-domain-security
  summary_line: TLSv1.3
slug: initial-therapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- Drug Discovery
- Small Molecule
- Oncology
- Life Sciences
- Preclinical
website: https://initialtx.com/
---
