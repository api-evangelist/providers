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
api_count: 1
apis:
- description: MonstarLab does not expose a public API surface.
  name: MonstarLab API
  slug: monstarlab-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/monstarlab-holdings/security/monstarlab-holdings-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/monstarlab-holdings-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/monstarlab-holdings/packages/monstarlab-holdings-packages.yml
  title: ''
  type: SDKs
  url: packages/monstarlab-holdings-packages.yml
- group: build
  href: https://artifacts.apis.io/monstarlab-holdings/packages/monstarlab-holdings-packages.yml
  title: ''
  type: Packages
  url: packages/monstarlab-holdings-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/monstar-lab
- group: auth
  href: https://artifacts.apis.io/monstarlab-holdings/security/monstarlab-holdings-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/monstarlab-holdings-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/monstarlab-holdings/hosts/monstarlab-holdings-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/monstarlab-holdings-hosts.yml
- group: other
  href: https://artifacts.apis.io/monstarlab-holdings/vendors/monstarlab-holdings-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/monstarlab-holdings-vendors.yml
- group: auth
  href: https://artifacts.apis.io/monstarlab-holdings/security/monstarlab-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monstarlab-holdings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monstar-lab.com
coverage:
  checked: '2026-12-19'
  detail: MonstarLab Holdings provides digital product development services and does not offer a public API.
  evidence:
  - status: 200
    url: https://monstar-lab.com
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Monstarlab is a global digital product development agency that partners with enterprises to deliver AI‑driven solutions, innovative design, and cutting‑edge technology across the Americas, Europe and Asia. The company offers services ranging from strategy and UX/UI design to full‑stack engineering, cloud migration, and data science, helping clients accelerate digital transformation and bring market‑leading products to life.
image: https://monstar-lab.com/builder/assets/MonstarlabOGP.png
layout: provider
modified: '2026-12-16'
name: MonstarLab Holdings
nav: Providers
network: true
overview: MonstarLab Holdings is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Digital Transformation, Design, and Engineering.
random_paper: 16
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 8.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.56
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.9
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MonstarLab Holdings Domain Security
  slug: monstarlab-holdings-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: MonstarLab Holdings Vulnerability Disclosure
  slug: monstarlab-holdings-vulnerability-disclosure
  summary_line: no policy recorded
slug: monstarlab-holdings
tags:
- Company
- Artificial Intelligence
- Digital Transformation
- Design
- Engineering
website: https://monstar-lab.com
---
