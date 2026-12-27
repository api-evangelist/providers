---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.labii.dev
  baseurl_source: declared
  description: 'Labii API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Labii API
  slug: labii-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/labii/rules/labii-rules.yml
  title: ''
  type: Spectral
  url: rules/labii-rules.yml
- group: design
  href: https://artifacts.apis.io/labii/vocabulary/labii-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/labii-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/labii/authentication/labii-authentication.yml
  title: ''
  type: Authentication
  url: authentication/labii-authentication.yml
- group: design
  href: https://artifacts.apis.io/labii/conformance/labii-conformance.yml
  title: ''
  type: Conformance
  url: conformance/labii-conformance.yml
- group: agent
  href: https://artifacts.apis.io/labii/llms/labii-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/labii-llms.txt
- group: agent
  href: https://artifacts.apis.io/labii/well-known/labii-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/labii-well-known.yml
- group: other
  href: https://artifacts.apis.io/labii/hosts/labii-hosts.yml
  title: ''
  type: Hosts
  url: hosts/labii-hosts.yml
- group: other
  href: https://artifacts.apis.io/labii/vendors/labii-vendors.yml
  title: ''
  type: Vendors
  url: vendors/labii-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.labii.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.labii.com/support
- group: auth
  title: ''
  type: Security
  url: https://www.labii.com/features/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.labii.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.labii.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.labii.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.labii.com/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.labii.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Labii
- group: auth
  href: https://artifacts.apis.io/labii/security/labii-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/labii-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.labii.com/
coverage:
  checked: '2026-11-09'
  detail: Documentation is publicly available but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.labii.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Labii is a full-stack laboratory digitalization platform offering an Electronic Lab Notebook (ELN), Laboratory Information Management System (LIMS), and related tools to streamline research workflows, ensure data integrity, and comply with regulations such as 21 CFR Part 11. Founded in 2014, Labii provides cloud‑based solutions for managing experiments, inventory, and data analysis, supporting scientists in academia and industry. The platform includes features like electronic signatures, audit trails, inventory tracking, and integration with instruments and third‑party services, aiming to accelerate scientific discovery and improve lab efficiency.
image: https://www.labii.com/media/labii-og-default.jpg
layout: provider
modified: '2026-11-09'
name: Labii
nav: Providers
network: true
overview: 'Labii is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ELN, LIMS, Laboratory, and Digital Health.


  The Labii catalog on APIs.io includes 1 Spectral governance ruleset.


  Labii''s developer surface includes authentication, support, pricing, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Labii API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: labii-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 12.1
      score: 19.6
      weight: 0.15
    base: 29.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.82
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 12.8
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/labii/labii-2026-12-08T223754.png
security:
- kind: authentication
  name: Labii Authentication
  slug: labii-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Labii Domain Security
  slug: labii-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: labii
tags:
- Company
- ELN
- LIMS
- Laboratory
- Digital Health
- Software-as-a-Service
website: https://www.labii.com/
---
