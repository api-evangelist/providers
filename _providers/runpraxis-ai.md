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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/runpraxis-ai/hosts/runpraxis-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/runpraxis-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/runpraxis-ai/integrations/runpraxis-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/runpraxis-ai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/runpraxis-ai/security/runpraxis-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runpraxis-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runpraxis.ai
- group: company
  title: ''
  type: Blog
  url: https://runpraxis.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.runpraxis.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runpraxis.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runpraxis.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://runpraxis.ai/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runpraxis
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://runpraxis.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://runpraxis.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://runpraxis.ai/security
- group: other
  title: ''
  type: ExitAssistance
  url: https://runpraxis.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: Praxis is a pre-launch, waitlist-only law-firm AI product whose Framer marketing site (runpraxis.ai) links no docs, API reference or developer program; /docs and /pricing return 404, there is no llms.txt, app.runpraxis.ai is only a customer login, and the runpraxis GitHub org has no public repositories.
  evidence:
  - status: 200
    url: https://runpraxis.ai
  - status: 404
    url: https://runpraxis.ai/docs
  - status: 404
    url: https://runpraxis.ai/llms.txt
  - status: 404
    url: https://runpraxis.ai/pricing
  - status: 200
    url: https://app.runpraxis.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Praxis (Praxis Legal Inc.) builds AI teammates that run the operations of a law firm, from first inquiry to paid invoice: agents that answer leads, clear conflicts, send engagement letters, onboard clients, keep matters moving and handle billing, with lawyers approving the work. It connects to the calendar, email, e-signature, document management, billing and practice-management tools firms already use. Backed by Y Combinator and currently in early access; it publishes no public API or developer documentation.'
image: https://framerusercontent.com/assets/jrnYXr4J7PVMeDZwCWGoRcA5C8.png
layout: provider
modified: '2026-12-23'
name: Praxis
nav: Providers
network: true
overview: 'Praxis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Practice Management, Law Firm Software, Client Intake, and Billing.


  Praxis'' developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Praxis Plans Pricing
  plan_count: 0
  slug: runpraxis-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Praxis Rate Limits
  slug: runpraxis-ai-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 12.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Praxis Domain Security
  slug: runpraxis-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: runpraxis-ai
tags:
- Legal Tech
- Practice Management
- Law Firm Software
- Client Intake
- Billing
website: https://runpraxis.ai
---
