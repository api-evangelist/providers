---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Open access
  onboarding: open
  pricing: enterprise
  public: true
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PAVE is FRUIT's proprietary protocol for making represented human judgment callable by AI and agentic systems, with a Model Context Protocol integration (io.byfruit/human-judgment, registered metadata
  name: PAVE Human Judgment MCP
  slug: pave
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/byfruit-io/lifecycle/byfruit-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/byfruit-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/byfruit-io/lifecycle/byfruit-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/byfruit-io-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/byfruit-io/hosts/byfruit-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/byfruit-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/byfruit-io/integrations/byfruit-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/byfruit-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/byfruit-io/security/byfruit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/byfruit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://byfruit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://byfruit.io/pave/
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/PAVE-Protocol/spec
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PAVE-Protocol
- group: company
  title: ''
  type: Newsroom
  url: https://byfruit.io/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://byfruit.io/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://byfruit.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://byfruit.io/terms/
coverage:
  checked: '2026-12-24'
  detail: FRUIT's public PAVE spec repo says detailed technical specifications and implementation materials are not distributed publicly and are available only by contacting hello@byfruit.io about access and licensing, and the MCP registry entry io.byfruit/human-judgment is metadata-only with no remote endpoint.
  evidence:
  - status: 200
    url: https://raw.githubusercontent.com/PAVE-Protocol/spec/HEAD/spec/README.md
  - status: 200
    url: https://registry.modelcontextprotocol.io/v0/servers?search=byfruit
  - status: 200
    url: https://byfruit.io/pave/
  reason: sales-gate
  state: gated
created: '2026-12-24'
description: FRUIT (FRUIT Holdings, Inc.) is an origination company founded by Angela Benton that observes shifts in technology, culture, markets and human behavior and turns original ideas into products, companies and infrastructure. Its main project is PAVE, an in-development protocol that lets AI and agentic systems call on represented human judgment and authority within a defined scope, keeping provenance, permission and attribution attached to the person it came from. FRUIT lists a Human Judgment MCP server (io.byfruit/human-judgment) in the MCP registry as a PAVE integration; the registry entry says public access is not currently available.
image: https://byfruit.io/assets/pave/og-pave.png
layout: provider
modified: '2026-12-24'
name: FRUIT
nav: Providers
network: true
overview: 'FRUIT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Human Judgment, and Human-in-the-loop.


  FRUIT''s developer surface includes documentation, API reference, support, and 10 more developer resources.'
plans:
- name: FRUIT Plans Pricing
  plan_count: 0
  slug: byfruit-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: FRUIT Rate Limits
  slug: byfruit-io-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.03
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FRUIT Authentication
  slug: byfruit-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: FRUIT Domain Security
  slug: byfruit-io-domain-security
  summary_line: TLSv1.3
slug: byfruit-io
tags:
- Company
- MCP
- AI Agents
- Human Judgment
- Human-in-the-loop
- Protocol
- Provenance
website: https://byfruit.io/
---
