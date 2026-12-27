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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal for GrantSonar providing API documentation and MCP access.
  name: GrantSonar API
  slug: grantsonar-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/grantsonar-com/plans/grantsonar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grantsonar-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/grantsonar-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/grantsonar-com/security/grantsonar-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/grantsonar-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/grantsonar-com/llms/grantsonar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grantsonar-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/grantsonar-com/well-known/grantsonar-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grantsonar-com-security.txt
- group: agent
  href: https://artifacts.apis.io/grantsonar-com/well-known/grantsonar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grantsonar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/grantsonar-com/hosts/grantsonar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grantsonar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/grantsonar-com/vendors/grantsonar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grantsonar-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grantsonar.com/terms
- group: build
  title: ''
  type: SDKs
  url: https://grantsonar.com/for/libraries
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grantsonar.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://grantsonar.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://grantsonar.com/press
- group: start
  title: ''
  type: Login
  url: https://grantsonar.com/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://grantsonar.com/developers
- group: company
  title: ''
  type: Blog
  url: https://grantsonar.com/blog
- group: auth
  href: https://artifacts.apis.io/grantsonar-com/security/grantsonar-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/grantsonar-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/grantsonar-com/security/grantsonar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grantsonar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grantsonar.com/
coverage:
  checked: '2026-11-10'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://grantsonar.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: GrantSonar provides an AI‑powered grant‑making platform that helps public sector and nonprofit organizations discover, apply for, and manage grant opportunities. The service offers tools for searching grants across federal, state, and private programs, automating application workflows, and tracking award status. It supports a wide range of sectors including transportation, infrastructure, community development, health, education, and the arts, aiming to simplify the complex grant landscape for municipalities, schools, nonprofits, and other public entities.
image: https://grantsonar.com/opengraph-image
layout: provider
modified: '2026-11-10'
name: GrantSonar
nav: Providers
network: true
overview: 'GrantSonar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Grants, Public Sector, Non-Profit, and Infrastructure.


  GrantSonar''s developer surface includes pricing, engineering blog, and 17 more developer resources.'
plans:
- name: GrantSonar Plans Pricing
  plan_count: 5
  slug: grantsonar-com-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 18.4
      score: 14.8
      weight: 0.15
    base: 22.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 19.1
    discoverability: 76.8
    operational_transparency: 9.5
  previous_composite: 22.0
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grantsonar-com/grantsonar-com-2026-12-08T213122.png
security:
- kind: domain-security
  name: GrantSonar Domain Security
  slug: grantsonar-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: GrantSonar Vulnerability Disclosure
  slug: grantsonar-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: grantsonar-com
tags:
- Artificial Intelligence
- Grants
- Public Sector
- Non-Profit
- Infrastructure
- Education
website: https://grantsonar.com/
---
