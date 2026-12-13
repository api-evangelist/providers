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
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.1
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: PulseGate provides a public index of software projects but does not expose a public developer API.
  name: PulseGate API
  slug: pulsegate-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/pulsegate-ai/integrations/pulsegate-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pulsegate-ai-integration-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://www.pulsegate.ai/terms
- group: agent
  href: https://artifacts.apis.io/pulsegate-ai/llms/pulsegate-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pulsegate-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/pulsegate-ai/well-known/pulsegate-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pulsegate-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pulsegate-ai/hosts/pulsegate-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pulsegate-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pulsegate-ai/vendors/pulsegate-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pulsegate-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PulseGate
- group: auth
  href: https://artifacts.apis.io/pulsegate-ai/security/pulsegate-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pulsegate-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pulsegate-ai/security/pulsegate-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pulsegate-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pulsegate.ai/
- group: company
  title: ''
  type: About
  url: https://www.pulsegate.ai/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pulsegate.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pulsegate.ai/terms
- group: operate
  title: ''
  type: Contact
  url: https://www.pulsegate.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://www.pulsegate.ai/blog
coverage:
  checked: '2026-12-06'
  detail: Main site blocks bots with a 403 challenge and renders content via JavaScript, preventing automated discovery of any API specifications.
  evidence:
  - status: 403
    url: https://pulsegate.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: PulseGate is a global software index that aggregates public signals from repositories, app stores, and launch platforms to provide a comprehensive, AI‑enhanced view of the software ecosystem. It helps product teams, analysts, and developers discover emerging projects, track changes, and understand market trends through publicly available evidence. Operated by Dymaxio s.r.o. and founded by Lukas Nacovsky, PulseGate combines specialized AI agents with human supervision to deliver actionable insights across the software landscape.
layout: provider
modified: '2026-11-22'
name: PulseGate
nav: Providers
network: true
overview: 'PulseGate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Index, Artificial Intelligence, and Analytics.


  PulseGate''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 15.1
      score: 18.2
      weight: 0.15
    base: 11.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PulseGate Domain Security
  slug: pulsegate-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PulseGate Vulnerability Disclosure
  slug: pulsegate-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pulsegate-ai
tags:
- Company
- Software
- Index
- Artificial Intelligence
- Analytics
- Global
website: https://pulsegate.ai/
---
