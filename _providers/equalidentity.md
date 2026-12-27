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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Equalidentity Agentic Access
  operation_count: 38
  slug: equalidentity-agentic-access
  summary_line: 38 operations · 36 acting
api_count: 36
apis:
- baseURL: https://api.test.equal.in
  baseurl_source: declared
  description: The Business API from Equalidentity, for business.
  name: Equalidentity Business API
  slug: equalidentity-business-api
- baseURL: https://business-api.test.equal.in
  baseurl_source: declared
  description: The Ie API from Equalidentity, for ie.
  name: Equalidentity Ie API
  slug: equalidentity-ie-api
- baseURL: https://business-api.test.equal.in
  baseurl_source: declared
  description: The New Endpoint 1 API from Equalidentity, for new endpoint 1.
  name: Equalidentity New Endpoint 1 API
  slug: equalidentity-new-endpoint-1-api
- baseURL: https://business-api.test.equal.in
  baseurl_source: declared
  description: The New Endpoint API from Equalidentity, for new endpoint.
  name: Equalidentity New Endpoint API
  slug: equalidentity-new-endpoint-api
- baseURL: https://api.staging.equal.in/pfm
  baseurl_source: spec
  description: The Sdk API from Equalidentity, for sdk.
  name: Equalidentity SDK API
  slug: equalidentity-sdk-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/equalidentity/agentic-access/equalidentity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/equalidentity-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/equalidentity/plans/equalidentity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/equalidentity-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/equalidentity/rules/equalidentity-rules.yml
  title: ''
  type: Spectral
  url: rules/equalidentity-rules.yml
- group: agent
  href: https://artifacts.apis.io/equalidentity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/equalidentity/conventions/equalidentity-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/equalidentity-conventions.yml
- group: design
  href: https://artifacts.apis.io/equalidentity/conventions/equalidentity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/equalidentity-conventions.yml
- group: auth
  href: https://artifacts.apis.io/equalidentity/authentication/equalidentity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/equalidentity-authentication.yml
- group: design
  href: https://artifacts.apis.io/equalidentity/errors/equalidentity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/equalidentity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/equalidentity/conformance/equalidentity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/equalidentity-conformance.yml
- group: agent
  href: https://artifacts.apis.io/equalidentity/llms/equalidentity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/equalidentity-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://equal.in/common/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://support.equal.in/support/home
- group: commercial
  title: ''
  type: Pricing
  url: https://equal.in/employment/pricing/
- group: other
  title: ''
  type: Leadership
  url: https://equal.in/common/team/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.equal.in/reference/getting-started-with-your-api
- group: docs
  title: ''
  type: Documentation
  url: https://developer.equal.in/
- group: other
  href: https://artifacts.apis.io/equalidentity/hosts/equalidentity-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/equalidentity-hosts.yml
- group: other
  href: https://artifacts.apis.io/equalidentity/vendors/equalidentity-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/equalidentity-vendors.yml
- group: auth
  href: https://artifacts.apis.io/equalidentity/security/equalidentity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equalidentity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equal.in/
created: '2026-12-01'
description: 'Equalidentity is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://equal.in/Open-Graph-Image.png
layout: provider
modified: '2026-12-01'
name: Equalidentity
nav: Providers
network: true
overview: 'Equalidentity publishes 36 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Business API, Ie API, New Endpoint 1 API, and 2 more. Tagged areas include Data Sharing, Financial Services, Employee Verification, Identity Verification, and Account Aggregator.


  The Equalidentity catalog on APIs.io includes 1 Spectral governance ruleset.


  Equalidentity''s developer surface includes authentication, support, pricing, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Equalidentity Plans Pricing
  plan_count: 1
  slug: equalidentity-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Equalidentity API Rules
  rule_count: 35
  severity_counts:
    error: 22
    hint: 0
    info: 6
    warn: 7
  slug: equalidentity-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.5
    catalog_earned_first_party: 8.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 35.5
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 57.2
    developer_ergonomics: 39.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Equalidentity Authentication
  slug: equalidentity-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Equalidentity Domain Security
  slug: equalidentity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: equalidentity-bank-statement-analytics
  slug: equalidentity-bank-statement-analytics
  url: https://artifacts.apis.io/equalidentity/skills/equalidentity-bank-statement-analytics.md
slug: equalidentity
tags:
- Data Sharing
- Financial Services
- Employee Verification
- Identity Verification
- Account Aggregator
- AI Analytics
website: https://equal.in/
---
