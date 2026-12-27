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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FamRelay provides a permissioned relay API for families and teams to share selected facts across AI assistants. Documentation is available at the Getting Started page.
  name: FamRelay API
  slug: famrelay-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/famrelay-ai/authentication/famrelay-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/famrelay-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/famrelay-ai/well-known/famrelay-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/famrelay-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/famrelay-ai/hosts/famrelay-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/famrelay-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/famrelay-ai/vendors/famrelay-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/famrelay-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://famrelay.ai/terms.html
- group: auth
  href: https://artifacts.apis.io/famrelay-ai/security/famrelay-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/famrelay-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/famrelay-ai/security/famrelay-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/famrelay-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://famrelay.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://famrelay.ai/get-started
- group: other
  title: ''
  type: HowItWorks
  url: https://famrelay.ai/how-it-works
- group: other
  title: ''
  type: UseCases
  url: https://famrelay.ai/use-cases
- group: auth
  title: ''
  type: Security
  url: https://famrelay.ai/security
- group: commercial
  title: ''
  type: Privacy
  url: https://famrelay.ai/privacy
- group: operate
  title: ''
  type: Contact
  url: https://famrelay.ai/about
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI or other machine‑readable contract was found on the site or API host.
  evidence:
  - status: 200
    url: https://famrelay.ai/openapi.json
  - status: 404
    url: https://famrelay.ai/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: FamRelay is a permissioned relay that lets families and small teams share selected facts across AI assistants without merging accounts or exposing entire conversations. It enables item‑level permission, letting users approve, edit, or expire shared details, and works between different assistants or the same user's multiple assistants. The service connects via the Model Context Protocol, an open standard for tool integration, and aims to reduce repetitive information sharing in daily life.
image: https://www.famrelay.ai/assets/img/og-image.png
layout: provider
modified: '2026-11-07'
name: FamRelay
nav: Providers
network: true
overview: 'FamRelay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Family, Collaboration, and Privacy.


  FamRelay''s developer surface includes authentication, getting-started guide, privacy policy, and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 15.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.42
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FamRelay Authentication
  slug: famrelay-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FamRelay Domain Security
  slug: famrelay-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: FamRelay Vulnerability Disclosure
  slug: famrelay-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: famrelay-ai
tags:
- Company
- Artificial Intelligence
- Family
- Collaboration
- Privacy
- Relay
website: https://famrelay.ai/
---
