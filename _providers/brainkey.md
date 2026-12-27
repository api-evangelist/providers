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
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.brainkey.ai/trust
- group: auth
  href: https://artifacts.apis.io/brainkey/security/brainkey-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/brainkey-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brainkey/well-known/brainkey-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brainkey-security.txt
- group: agent
  href: https://artifacts.apis.io/brainkey/well-known/brainkey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brainkey-well-known.yml
- group: other
  href: https://artifacts.apis.io/brainkey/hosts/brainkey-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brainkey-hosts.yml
- group: other
  href: https://artifacts.apis.io/brainkey/vendors/brainkey-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brainkey-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.brainkey.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BrainKey
- group: auth
  href: https://artifacts.apis.io/brainkey/security/brainkey-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/brainkey-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/brainkey/security/brainkey-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brainkey-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brainkey/security/brainkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brainkey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brainkey.ai/
coverage:
  checked: '2026-12-16'
  detail: No machine‑readable API contract (OpenAPI/AsyncAPI/GraphQL) was found despite probing common spec URLs on the API host.
  evidence:
  - status: '000'
    url: https://api.brainkey.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-11'
description: BrainKey provides a personal 3D brain dashboard powered by AI, enabling individuals and researchers to explore MRI scans, discover biomarkers, and gain actionable insights into brain health. Founded by neuroscientists, the platform aims to make complex neuroimaging data accessible and understandable for everyone, supporting both personal health monitoring and scientific research.
image: https://www.brainkey.ai/assets/images/b-meta-logo.jpg
layout: provider
modified: '2026-12-11'
name: BrainKey
nav: Providers
network: true
overview: 'BrainKey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Neuroimaging, Health, and Research.


  BrainKey''s developer surface includes documentation and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 12.1
      score: 13.7
      weight: 0.15
    base: 12.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 14.3
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BrainKey Domain Security
  slug: brainkey-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: BrainKey Vulnerability Disclosure
  slug: brainkey-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: BrainKey Trust Center
  slug: brainkey-trust-center
  summary_line: HIPAA
slug: brainkey
tags:
- Company
- Artificial Intelligence
- Neuroimaging
- Health
- Research
- Dashboards
website: https://www.brainkey.ai/
---
