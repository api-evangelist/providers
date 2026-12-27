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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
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
  score: 22.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Keragon API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Keragon API
  slug: keragon-api
artifact_total: 8
asyncapis:
- description: ''
  name: Keragon Webhooks
  slug: keragon-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/keragon/plans/keragon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keragon-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keragon/rules/keragon-rules.yml
  title: ''
  type: Spectral
  url: rules/keragon-rules.yml
- group: design
  href: https://artifacts.apis.io/keragon/vocabulary/keragon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keragon-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/keragon/asyncapi/keragon-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/keragon-webhooks.yml
- group: build
  href: https://artifacts.apis.io/keragon/cli/keragon-cli.yml
  title: ''
  type: CLI
  url: cli/keragon-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.keragon.com/security
- group: auth
  href: https://artifacts.apis.io/keragon/authentication/keragon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keragon-authentication.yml
- group: design
  href: https://artifacts.apis.io/keragon/conformance/keragon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keragon-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keragon/llms/keragon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keragon-llms.txt
- group: auth
  href: https://artifacts.apis.io/keragon/well-known/keragon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keragon-security.txt
- group: auth
  href: https://artifacts.apis.io/keragon/well-known/keragon-keragon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keragon-keragon-security.txt
- group: agent
  href: https://artifacts.apis.io/keragon/well-known/keragon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keragon-well-known.yml
- group: other
  href: https://artifacts.apis.io/keragon/hosts/keragon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keragon-hosts.yml
- group: other
  href: https://artifacts.apis.io/keragon/vendors/keragon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keragon-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.keragon.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://keragon.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://www.keragon.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keragon.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.keragon.com/categories/news
- group: auth
  href: https://artifacts.apis.io/keragon/security/keragon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/keragon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/keragon/security/keragon-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keragon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keragon/security/keragon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keragon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keragon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.keragon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.keragon.com/
- group: company
  title: ''
  type: Blog
  url: https://www.keragon.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.keragon.com/contact-sales
- group: operate
  title: ''
  type: Support
  url: https://help.keragon.com/
coverage:
  checked: '2026-11-15'
  detail: Provider docs at https://help.keragon.com are HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://help.keragon.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Keragon provides a healthcare automation platform that connects and orchestrates over 400 healthcare tools, enabling AI‑driven agents to handle patient intake, appointment scheduling, billing, and compliance tasks. The solution offers pre‑built workflows for mental health, dental, med‑spa, primary care and more, with integrations to major EHRs and practice management systems. Keragon emphasizes security with SOC 2 Type II and HIPAA compliance, and offers a trust center for data protection. Its AI agents can automate reminders, no‑show recovery, insurance verification, and patient engagement, accelerating practice efficiency and improving care delivery.
image: https://cdn.prod.website-files.com/63510a2aca87d1e52f9f91e9/6352401b087c6f16cf29627d_opengraph.png
layout: provider
modified: '2026-11-15'
name: Keragon
nav: Providers
network: true
overview: 'Keragon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Automation, Artificial Intelligence, Integration, and Compliance.


  The Keragon catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Keragon''s developer surface includes CLI, authentication, documentation, engineering blog, pricing, support, and 22 more developer resources.'
plans:
- name: Keragon Plans Pricing
  plan_count: 7
  slug: keragon-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Keragon API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: keragon-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 12.1
      score: 27.0
      weight: 0.15
    base: 39.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.77
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 19.3
    developer_ergonomics: 46.5
    discoverability: 76.8
    operational_transparency: 31.0
  previous_composite: 41.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keragon/keragon-2026-12-08T222628.png
security:
- kind: authentication
  name: Keragon Authentication
  slug: keragon-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Keragon Domain Security
  slug: keragon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Keragon Vulnerability Disclosure
  slug: keragon-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Keragon Trust Center
  slug: keragon-trust-center
  summary_line: SOC 2, HIPAA
slug: keragon
tags:
- Healthcare
- Automation
- Artificial Intelligence
- Integration
- Compliance
- Company
website: https://keragon.com/
---
