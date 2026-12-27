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
- description: Profusia AI provides a collaborative AI workspace platform with modules Docs, Projects, Live, Audience.
  name: Profusia API
  slug: profusia-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://profusia.ai/trust
- group: agent
  href: https://artifacts.apis.io/profusia-ai/llms/profusia-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/profusia-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/profusia-ai/well-known/profusia-ai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/profusia-ai-www-security.txt
- group: auth
  href: https://artifacts.apis.io/profusia-ai/well-known/profusia-ai-www-dev-profusia-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/profusia-ai-www-dev-profusia-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/profusia-ai/well-known/profusia-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/profusia-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/profusia-ai/well-known/profusia-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/profusia-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/profusia-ai/hosts/profusia-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/profusia-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/profusia-ai/vendors/profusia-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/profusia-ai-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://profusia.ai/guides/plans
- group: start
  title: ''
  type: Login
  url: https://profusia.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://profusia.ai/help/getting-started-the-short-list-for-a-new-person
- group: auth
  href: https://artifacts.apis.io/profusia-ai/security/profusia-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/profusia-ai-trust-center.yml
- group: docs
  title: ''
  type: Documentation
  url: https://profusia.ai/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://profusia.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://profusia.ai/privacy
- group: auth
  href: https://artifacts.apis.io/profusia-ai/security/profusia-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/profusia-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/profusia-ai/security/profusia-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/profusia-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://profusia.ai/
coverage:
  checked: '2026-11-21'
  detail: Main site renders content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://profusia.ai/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Profusia AI provides a collaborative AI workspace platform that enables users to create, organize, and share AI‑generated reports, dashboards, and client pages. The product offers four core modules—Docs, Projects, Live, and Audience—each designed to streamline the workflow of AI‑assisted content creation. Users can connect their own AI assistants, such as Claude or ChatGPT, to the platform, and integrate with Google Docs and Sheets in a write‑only, opt‑in manner. The service emphasizes privacy by default, requiring explicit sharing links for any public access, and enforces strict content policies across its self‑contained HTML pages.
image: https://www.profusia.ai/assets/og.png
layout: provider
modified: '2026-11-21'
name: Profusia AI
nav: Providers
network: true
overview: 'Profusia AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Workspace, Privacy, and Automation.


  Profusia AI''s developer surface includes pricing, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 21.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Profusia AI Domain Security
  slug: profusia-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Profusia AI Vulnerability Disclosure
  slug: profusia-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Profusia AI Trust Center
  slug: profusia-ai-trust-center
  summary_line: trust center published
slug: profusia-ai
tags:
- Artificial Intelligence
- Collaboration
- Workspace
- Privacy
- Automation
- Company
website: https://profusia.ai/
---
