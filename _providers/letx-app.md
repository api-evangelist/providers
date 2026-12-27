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
    agent_skills: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/letx-app/plans/letx-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/letx-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/letx-app/changelog/letx-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/letx-app-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://letx.app/security/
- group: agent
  href: https://artifacts.apis.io/letx-app/llms/letx-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/letx-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/letx-app/well-known/letx-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/letx-app-security.txt
- group: agent
  href: https://artifacts.apis.io/letx-app/well-known/letx-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/letx-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/letx-app/hosts/letx-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/letx-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/letx-app/vendors/letx-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/letx-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://letx.app/terms/
- group: operate
  title: ''
  type: Support
  url: https://letx.app/help/
- group: auth
  title: ''
  type: Security
  url: https://letx.app/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://letx.app/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://letx.app/pricing/
- group: start
  title: ''
  type: Login
  url: https://letx.app/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Shahriar-Labs
- group: operate
  title: ''
  type: ChangeLog
  url: https://letx.app/changelog/
- group: company
  title: ''
  type: Blog
  url: https://letx.app/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://letx.app/learn/cvpr-latex-template/
- group: auth
  href: https://artifacts.apis.io/letx-app/security/letx-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/letx-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/letx-app/security/letx-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/letx-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/letx-app/security/letx-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/letx-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://letx.app/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://letx.app/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-15'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://letx.app/learn/course/getting-started/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: LetX is a free online collaborative LaTeX editor and Overleaf alternative, enabling research teams, universities, and classrooms to write, edit, and compile LaTeX documents in real time. Founded by Shahab Shahriar Antor and Ashraful Kabir Alif under Shahriar Labs, LetX offers templates, AI assistance via Lexi, and integrates with startup programs like NVIDIA Inception and Google for Startups.
image: https://letx.app/og-image.png
layout: provider
modified: '2026-11-15'
name: LetX
nav: Providers
network: true
overview: 'LetX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include LaTeX, Collaboration, Education, Open Source, and Startups.


  LetX''s developer surface includes changelog, support, pricing, engineering blog, getting-started guide, and 18 more developer resources.'
plans:
- name: LetX Plans Pricing
  plan_count: 6
  slug: letx-app-plans-pricing
random_paper: 11
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 18.4
      score: 30.9
      weight: 0.15
    base: 30.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.08
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 24.9
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/letx-app/letx-app-2026-12-08T224459.png
security:
- kind: domain-security
  name: LetX Domain Security
  slug: letx-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LetX Vulnerability Disclosure
  slug: letx-app-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: LetX Trust Center
  slug: letx-app-trust-center
  summary_line: SOC 2, ISO 27001
slug: letx-app
tags:
- LaTeX
- Collaboration
- Education
- Open Source
- Startups
website: https://letx.app/
---
