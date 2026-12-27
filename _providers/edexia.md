---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/edexia/integrations/edexia-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/edexia-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/edexia/plans/edexia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edexia-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/edexia/llms/edexia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edexia-llms.txt
- group: auth
  href: https://artifacts.apis.io/edexia/well-known/edexia-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/edexia-www-security.txt
- group: auth
  href: https://artifacts.apis.io/edexia/well-known/edexia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/edexia-security.txt
- group: agent
  href: https://artifacts.apis.io/edexia/well-known/edexia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edexia-well-known.yml
- group: other
  href: https://artifacts.apis.io/edexia/hosts/edexia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edexia-hosts.yml
- group: other
  href: https://artifacts.apis.io/edexia/vendors/edexia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edexia-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://edexia.com/team/glenn
- group: auth
  href: https://artifacts.apis.io/edexia/security/edexia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/edexia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/edexia/security/edexia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edexia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edexia.com/
- group: company
  title: ''
  type: About
  url: https://edexia.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://edexia.com/guides
- group: operate
  title: ''
  type: FAQ
  url: https://edexia.com/faq
- group: company
  title: ''
  type: Blog
  url: https://edexia.com/articles
- group: start
  title: ''
  type: SignUp
  url: https://edexia.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.edexia.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edexia.com/privacy/general-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edexia.com/privacy/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://edexia.com/privacy/certifications-and-data-transfers
created: '2026-12-15'
description: 'Edexia (Edexia Pty Ltd) is a Y Combinator-backed edtech company building an AI teaching assistant for schools that spans the teaching cycle: teachers plan lessons, create activities and practice from their school''s own material, and give personalised feedback and marking against their own rubrics, with teachers keeping the final say on every grade. It serves teachers, students and school leaders through a web app at app.edexia.com. No public developer API, API reference or developer portal is published on its site.'
image: https://edexia.com/edexia-logo.png
layout: provider
modified: '2026-12-15'
name: Edexia
nav: Providers
network: true
overview: 'Edexia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Artificial Intelligence, and Assessment.


  Edexia''s developer surface includes documentation, FAQ, engineering blog, signup flow, and 17 more developer resources.'
plans:
- name: Edexia Plans Pricing
  plan_count: 2
  slug: edexia-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 18.4
      score: 22.4
      weight: 0.15
    base: 19.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.6
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Edexia Domain Security
  slug: edexia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Edexia Vulnerability Disclosure
  slug: edexia-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: edexia
tags:
- Company
- Education
- EdTech
- Artificial Intelligence
- Assessment
- Grading
- Teaching
- Schools
website: https://edexia.com/
---
