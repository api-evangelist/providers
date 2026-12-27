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
- group: auth
  title: ''
  type: Security
  url: https://pci.com/security-policy
- group: auth
  href: https://artifacts.apis.io/pci/well-known/pci-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pci-security.txt
- group: agent
  href: https://artifacts.apis.io/pci/well-known/pci-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pci-well-known.yml
- group: other
  href: https://artifacts.apis.io/pci/hosts/pci-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pci-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pci.com/terms-of-use
- group: company
  title: ''
  type: Newsroom
  url: https://pci.com/news
- group: auth
  href: https://artifacts.apis.io/pci/security/pci-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pci-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pci/security/pci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pci-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pci.com
coverage:
  checked: '2026-12-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at known API hosts.
  evidence:
  - status: 0
    url: https://api.pci.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: PCI Pharma Services is a global contract development and manufacturing organization (CDMO) offering pharmaceutical development, sterile manufacturing, and analytical services. Inspired by tomorrow, PCI delivers innovative solutions through intelligence, ingenuity, and quality to accelerate drug development and bring therapies to market.
image: https://pci-web-assets.s3.amazonaws.com/web/globals/_1200x630_crop_center-center_82_none_ns/pci-social.jpg?mtime=1768897307
layout: provider
modified: '2026-12-15'
name: PCI Pharma Services
nav: Providers
network: true
overview: PCI Pharma Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharma, CDMO, Manufacturing, and Development.
random_paper: 36
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 12.1
      score: 14.2
      weight: 0.15
    base: 9.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.32
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PCI Pharma Services Domain Security
  slug: pci-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PCI Pharma Services Vulnerability Disclosure
  slug: pci-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pci
tags:
- Company
- Pharma
- CDMO
- Manufacturing
- Development
website: https://pci.com
---
