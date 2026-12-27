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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tabflows provides an API for healthcare clinic automation, documented on their pricing page.
  name: Tabflows API
  slug: tabflows-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/tabflows-com/plans/tabflows-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tabflows-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tabflows-com/changelog/tabflows-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tabflows-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.tabflows.com/compliance
- group: auth
  title: ''
  type: Security
  url: https://www.tabflows.com/compliance
- group: design
  href: https://artifacts.apis.io/tabflows-com/conformance/tabflows-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tabflows-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tabflows-com/llms/tabflows-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tabflows-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tabflows-com/a2a/tabflows-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tabflows-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/tabflows-com/well-known/tabflows-com-tabflows-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tabflows-com-tabflows-security.txt
- group: auth
  href: https://artifacts.apis.io/tabflows-com/well-known/tabflows-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tabflows-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tabflows-com/well-known/tabflows-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tabflows-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tabflows-com/hosts/tabflows-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tabflows-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tabflows-com/vendors/tabflows-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tabflows-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tabflows.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.tabflows.com/university/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tabflows.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tabflows.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.tabflows.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tabflows.com/blog/medical-va-onboarding-checklist-clinic-workflows
- group: company
  title: ''
  type: Website
  url: https://tabflows.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tabflows.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tabflows.com/pricing
- group: company
  title: ''
  type: About
  url: https://www.tabflows.com/about
- group: auth
  href: https://artifacts.apis.io/tabflows-com/security/tabflows-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tabflows-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tabflows-com/security/tabflows-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tabflows-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tabflows-com/security/tabflows-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tabflows-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tabflows.com/
created: '2026-11-26'
description: Tabflows is an AI‑native technology team dedicated to supporting independent healthcare clinics, especially Direct Primary Care and concierge practices. They provide software, AI automation, and operational support to streamline clinic workflows, integrate EHRs, and help teams grow without adding headcount.
image: https://www.tabflows.com/opengraph-image?5f8b0b45e462ce6e
layout: provider
modified: '2026-11-26'
name: Tabflows
nav: Providers
network: true
overview: 'Tabflows is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Healthcare, Automation, and Electronic Health Records.


  The Tabflows catalog on APIs.io includes 1 Spectral governance ruleset.


  Tabflows'' developer surface includes changelog, support, engineering blog, getting-started guide, documentation, pricing, and 20 more developer resources.'
plans:
- name: Tabflows Plans Pricing
  plan_count: 3
  slug: tabflows-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Tabflows API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: tabflows-com-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 12.1
      score: 23.7
      weight: 0.15
    base: 31.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.6
  coverage:
    artifact_dirs: 20
    catalog_earned: 43.5
    catalog_earned_first_party: 12.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 33.6
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tabflows Domain Security
  slug: tabflows-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tabflows Vulnerability Disclosure
  slug: tabflows-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Tabflows Trust Center
  slug: tabflows-com-trust-center
  summary_line: HIPAA
slug: tabflows-com
tags:
- Artificial Intelligence
- Healthcare
- Automation
- Electronic Health Records
website: https://tabflows.com/
---
