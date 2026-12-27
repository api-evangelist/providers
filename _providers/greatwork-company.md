---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Task-specific models behind one API.
  name: Great Work Labs API
  slug: great-work-labs-api
artifact_total: 6
asyncapis:
- description: ''
  name: Greatwork Company Webhooks
  slug: greatwork-company-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/greatwork-company/plans/greatwork-company-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/greatwork-company-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/greatwork-company/asyncapi/greatwork-company-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/greatwork-company-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/greatwork-company/security/greatwork-company-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/greatwork-company-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/greatwork-company/authentication/greatwork-company-authentication.yml
  title: ''
  type: Authentication
  url: authentication/greatwork-company-authentication.yml
- group: design
  href: https://artifacts.apis.io/greatwork-company/conformance/greatwork-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/greatwork-company-conformance.yml
- group: agent
  href: https://artifacts.apis.io/greatwork-company/llms/greatwork-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greatwork-company-llms.txt
- group: auth
  href: https://artifacts.apis.io/greatwork-company/well-known/greatwork-company-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/greatwork-company-security.txt
- group: auth
  href: https://artifacts.apis.io/greatwork-company/well-known/greatwork-company-labs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/greatwork-company-labs-security.txt
- group: auth
  href: https://artifacts.apis.io/greatwork-company/well-known/greatwork-company-bookkeeping-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/greatwork-company-bookkeeping-security.txt
- group: auth
  href: https://artifacts.apis.io/greatwork-company/well-known/greatwork-company-artifacts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/greatwork-company-artifacts-security.txt
- group: auth
  href: https://artifacts.apis.io/greatwork-company/well-known/greatwork-company-acupuncture-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/greatwork-company-acupuncture-security.txt
- group: agent
  href: https://artifacts.apis.io/greatwork-company/well-known/greatwork-company-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/greatwork-company-well-known.yml
- group: other
  href: https://artifacts.apis.io/greatwork-company/hosts/greatwork-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/greatwork-company-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://greatwork.company/news
- group: start
  title: ''
  type: GettingStarted
  url: https://greatwork.company/apps/joinwell
- group: auth
  href: https://artifacts.apis.io/greatwork-company/security/greatwork-company-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/greatwork-company-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/greatwork-company/security/greatwork-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greatwork-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greatwork.company/tools
- group: docs
  title: ''
  type: Documentation
  url: https://greatwork.company/apps/for/file-tools
- group: commercial
  title: ''
  type: Pricing
  url: https://greatwork.company/tools
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://greatwork.company/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://greatwork.company/terms
- group: operate
  title: ''
  type: Support
  url: https://greatwork.company/support
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://labs.greatwork.company/openapi.json
  - status: null
    url: https://labs.greatwork.company/mcp
  - status: 401
    url: https://acupuncture.greatwork.company/api/mcp
  - status: 200
    url: https://greatwork.company/tools
  reason: partner-login
  state: gated
created: '2026-12-19'
description: Great Basics (Great Work) provides a suite of file‑tool applications hosted at greatwork.company. Users can convert audio files, remove backgrounds, join PDFs, generate QR codes, and more, all via a web interface with a credit‑based pay‑per‑file model. The platform lists twelve distinct apps, offers free tools, and supports integrations with services like Zendesk, Google Workspace, and AI agents. Contact is via hello@greatwork.company, and the site includes privacy, terms, and support pages. © 2026 Great Work LLC.
image: https://greatwork.company/great-work.png
layout: provider
modified: '2026-12-19'
name: Great Basics (Great Work)
nav: Providers
network: true
overview: 'Great Basics (Great Work) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, File Tools, Web App, Credit Model, and Integration.


  The Great Basics (Great Work) catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Great Basics (Great Work)''s developer surface includes authentication, getting-started guide, documentation, pricing, support, and 18 more developer resources.'
plans:
- name: Great Basics (Great Work) Plans Pricing
  plan_count: 43
  slug: greatwork-company-plans-pricing
random_paper: 26
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 38.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.06
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 37.2
    discoverability: 85.7
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Great Basics (Great Work) Authentication
  slug: greatwork-company-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Great Basics (Great Work) Domain Security
  slug: greatwork-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Great Basics (Great Work) Vulnerability Disclosure
  slug: greatwork-company-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: greatwork-company
tags:
- Company
- File Tools
- Web App
- Credit Model
- Integration
website: https://greatwork.company/tools
---
