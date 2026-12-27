---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Ekacare's ABDM Connect integration
  name: Ekacare API
  slug: ekacare-api
artifact_total: 6
asyncapis:
- description: ''
  name: Ekacare Webhooks
  slug: ekacare-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/ekacare/plans/ekacare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ekacare-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ekacare/asyncapi/ekacare-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ekacare-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/ekacare/changelog/ekacare-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ekacare-changelog.yml
- group: auth
  href: https://artifacts.apis.io/ekacare/security/ekacare-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ekacare-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ekacare/authentication/ekacare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ekacare-authentication.yml
- group: agent
  href: https://artifacts.apis.io/ekacare/llms/ekacare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ekacare-llms.txt
- group: other
  href: https://artifacts.apis.io/ekacare/a2a/ekacare-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ekacare-a2a.yml
- group: other
  href: https://artifacts.apis.io/ekacare/hosts/ekacare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ekacare-hosts.yml
- group: other
  href: https://artifacts.apis.io/ekacare/vendors/ekacare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ekacare-vendors.yml
- group: build
  href: https://artifacts.apis.io/ekacare/packages/ekacare-packages.yml
  title: ''
  type: SDKs
  url: packages/ekacare-packages.yml
- group: build
  href: https://artifacts.apis.io/ekacare/packages/ekacare-packages.yml
  title: ''
  type: Packages
  url: packages/ekacare-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eka.care/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.eka.care/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eka-care
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.eka.care/docs/scribe/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://developer.eka.care/
- group: auth
  href: https://artifacts.apis.io/ekacare/security/ekacare-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ekacare-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ekacare/security/ekacare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ekacare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eka.care
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eka-care/echo-sdk
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.eka.care/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.eka.care/.well-known/skills/index.json
coverage:
  checked: '2026-12-01'
  detail: Documentation is publicly accessible but provides no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://developer.eka.care/docs/scribe/overview
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Ekacare provides an AI‑native health operating system delivering electronic medical records, patient portals, and ABDM‑compliant APIs for clinicians and developers. The platform offers modular products such as EkaDoc EMR, EkaScribe AI‑driven voice transcription, and EkaAgents, enabling seamless integration with Indian health initiatives and global standards.
image: https://cdn.prod.website-files.com/69aa8f05c1aa540cd7c00500/69afe6f412c45fc446f0af9a_image%20(59).png
layout: provider
modified: '2026-11-30'
name: Ekacare
nav: Providers
network: true
overview: 'Ekacare is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Electronic Health Records, Clinical Decision Support, Health AI, Healthcare Platform, and Developer APIs.


  The Ekacare catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Ekacare''s developer surface includes changelog, authentication, getting-started guide, API reference, and 18 more developer resources.'
plans:
- name: Ekacare Plans Pricing
  plan_count: 3
  slug: ekacare-plans-pricing
random_paper: 36
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 12.1
      score: 19.1
      weight: 0.15
    base: 36.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.55
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 43.5
    discoverability: 66.1
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ekacare Authentication
  slug: ekacare-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ekacare Domain Security
  slug: ekacare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ekacare Vulnerability Disclosure
  slug: ekacare-vulnerability-disclosure
  summary_line: no policy recorded
slug: ekacare
tags:
- Electronic Health Records
- Clinical Decision Support
- Health AI
- Healthcare Platform
- Developer APIs
- ABDM
- Patient Engagement
website: https://www.eka.care
---
