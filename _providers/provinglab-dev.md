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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Proving Lab services as described in the agent documentation.
  name: Proving Lab API
  slug: proving-lab-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://provinglab.dev/disclaimer/
- group: agent
  href: https://artifacts.apis.io/provinglab-dev/llms/provinglab-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/provinglab-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/provinglab-dev/well-known/provinglab-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/provinglab-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/provinglab-dev/well-known/provinglab-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/provinglab-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/provinglab-dev/hosts/provinglab-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/provinglab-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/provinglab-dev/vendors/provinglab-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/provinglab-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/provinglab-dev/security/provinglab-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/provinglab-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/provinglab-dev/security/provinglab-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/provinglab-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://provinglab.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://provinglab.dev/for-agents/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://provinglab.dev/disclaimer/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://provinglab.dev/privacy.html
- group: company
  title: ''
  type: Blog
  url: https://provinglab.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bubu89
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Bubu89/full-page-pdf-snap/releases/latest
coverage:
  checked: '2026-11-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite public documentation pages.
  evidence:
  - status: 200
    url: https://provinglab.dev/for-agents/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Proving Lab provides a platform for measuring browser tools and AI‑assisted development. It offers services such as citation extraction, OCR, and automated bibliography generation, delivering raw data and reproducible control runs for each claim. The site emphasizes open data, reproducibility, and detailed methodological transparency across web‑based research workflows.
image: https://provinglab.dev/screenshots/01_capture_en.png
layout: provider
modified: '2026-11-22'
name: Proving Lab
nav: Providers
network: true
overview: 'Proving Lab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Browser Tools, Artificial Intelligence, Data Extraction, and Open Science.


  Proving Lab''s developer surface includes documentation, engineering blog, changelog, and 12 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 16.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Proving Lab Domain Security
  slug: provinglab-dev-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Proving Lab Vulnerability Disclosure
  slug: provinglab-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: provinglab-dev
tags:
- Company
- Browser Tools
- Artificial Intelligence
- Data Extraction
- Open Science
- Reproducibility
website: https://provinglab.dev/
---
