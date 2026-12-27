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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/flowhub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.flowhub.com/trust
- group: agent
  href: https://artifacts.apis.io/flowhub/llms/flowhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowhub-llms.txt
- group: auth
  href: https://artifacts.apis.io/flowhub/well-known/flowhub-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flowhub-help-security.txt
- group: agent
  href: https://artifacts.apis.io/flowhub/well-known/flowhub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowhub-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowhub/hosts/flowhub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowhub-hosts.yml
- group: other
  href: https://artifacts.apis.io/flowhub/vendors/flowhub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowhub-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flowhub.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.flowhub.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flowhub.com/
- group: auth
  title: ''
  type: Security
  url: https://www.flowhub.com/partners/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flowhub.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flowhub.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.flowhub.com/learn/topics/news
- group: start
  title: ''
  type: Login
  url: https://billing.flowhub.com/signin
- group: docs
  title: ''
  type: Documentation
  url: https://help.flowhub.com/
- group: auth
  href: https://artifacts.apis.io/flowhub/security/flowhub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flowhub-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flowhub/security/flowhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowhub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flowhub.com/
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.flowhub.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Flowhub provides a comprehensive cannabis point‑of‑sale (POS) and agentic commerce platform, enabling dispensaries and retailers to manage compliant checkout, inventory, payments, loyalty, and online ecommerce. The solution includes AI‑driven tools, integrations with Metrc and other state‑mandated systems, and a suite of mobile apps for staff and customers. Flowhub aims to streamline operations, ensure regulatory compliance, and enhance the customer experience across both in‑store and digital channels.
image: https://www.flowhub.com/media/og/flowhub-emblem-card.png
layout: provider
modified: '2026-12-01'
name: Flowhub
nav: Providers
network: true
overview: 'Flowhub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cannabis, Point-of-Sale, Commerce, and Compliance.


  Flowhub''s developer surface includes support, pricing, documentation, and 16 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 23.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.4
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowhub/flowhub-2026-12-08T210048.png
security:
- kind: domain-security
  name: Flowhub Domain Security
  slug: flowhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Flowhub Trust Center
  slug: flowhub-trust-center
  summary_line: SOC 2
slug: flowhub
tags:
- Company
- Cannabis
- Point-of-Sale
- Commerce
- Compliance
website: https://www.flowhub.com/
---
