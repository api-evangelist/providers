---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/flask-do/plans/flask-do-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flask-do-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://flask.do/security
- group: agent
  href: https://artifacts.apis.io/flask-do/llms/flask-do-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flask-do-llms.txt
- group: agent
  href: https://artifacts.apis.io/flask-do/well-known/flask-do-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flask-do-well-known.yml
- group: other
  href: https://artifacts.apis.io/flask-do/hosts/flask-do-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flask-do-hosts.yml
- group: other
  href: https://artifacts.apis.io/flask-do/vendors/flask-do-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flask-do-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flask.do/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://flask.do/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flask.do/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://flask.do/pricing
- group: start
  title: ''
  type: Login
  url: https://flask.do/login
- group: auth
  href: https://artifacts.apis.io/flask-do/security/flask-do-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flask-do-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flask-do/security/flask-do-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flask-do-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flask-do/security/flask-do-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flask-do-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flask.do/
coverage:
  checked: '2026-11-08'
  detail: No machine‑readable API documentation or contract was found; the site provides only HTML pages.
  evidence:
  - status: 405
    url: https://api.flask.do/api/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Flask is the video feedback and collaboration workspace for teams editing with agents. It provides voice, camera, screen and drawing feedback that people and AI agents (via MCP) can act on. Founded in 2025 by Enrico Tartarotti, Flask aims to streamline video review for remote teams, offering a secure, user‑friendly platform for iterative feedback and AI‑enhanced editing.
image: https://flask.do/icon-512.png
layout: provider
modified: '2026-11-08'
name: Flask
nav: Providers
network: true
overview: 'Flask is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Collaboration, Feedback, Artificial Intelligence, and Remote Teams.


  Flask''s developer surface includes pricing and 14 more developer resources.'
plans:
- name: Flask Plans Pricing
  plan_count: 3
  slug: flask-do-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 21.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flask Domain Security
  slug: flask-do-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flask Vulnerability Disclosure
  slug: flask-do-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Flask Trust Center
  slug: flask-do-trust-center
  summary_line: PCI DSS
slug: flask-do
tags:
- Video
- Collaboration
- Feedback
- Artificial Intelligence
- Remote Teams
website: https://flask.do/
---
