---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/elite/plans/elite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elite-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/elite/conformance/elite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elite/llms/elite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elite-llms.txt
- group: agent
  href: https://artifacts.apis.io/elite/llms/elite-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elite-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/elite/well-known/elite-health-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elite-health-security.txt
- group: agent
  href: https://artifacts.apis.io/elite/well-known/elite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elite-well-known.yml
- group: other
  href: https://artifacts.apis.io/elite/hosts/elite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elite-hosts.yml
- group: build
  href: https://artifacts.apis.io/elite/integrations/elite-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/elite-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/elite/vendors/elite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elite-vendors.yml
- group: auth
  href: https://artifacts.apis.io/elite/security/elite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elitecompany.co/
- group: company
  title: Elite Health
  type: Website
  url: https://health.elitehq.ai/
- group: operate
  title: ''
  type: Support
  url: https://health.elitehq.ai/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://health.elitehq.ai/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.elitehq.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://health.elitehq.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://health.elitehq.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/this-is-elite
- group: other
  title: ''
  type: X
  url: https://x.com/elitedotai
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/elite
created: '2026-12-15'
description: Elite (YC-backed) builds AI that runs the work behind America's critical industries, starting with healthcare. Its Elite Health product provides AI voice agents for medical practices that answer every patient call, book appointments against a practice's real scheduling rules, and close the loop on referrals, refills, eligibility checks and balances around the clock across many specialties, integrating with EHR and practice-management systems such as Epic, athenahealth, eClinicalWorks and NextGen. Elite does not publish a public developer API or API documentation.
image: https://elitecompany.co/opengraph-image.jpg
layout: provider
modified: '2026-12-15'
name: Elite
nav: Providers
network: true
overview: 'Elite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice Agents, Healthcare, and Patient Communication.


  Elite''s developer surface includes support and 19 more developer resources.'
plans:
- name: Elite Plans Pricing
  plan_count: 1
  slug: elite-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Elite Rate Limits
  slug: elite-rate-limits
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 12.1
      score: 15.5
      weight: 0.15
    base: 19.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.5
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    conformance: first-party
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
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elite Domain Security
  slug: elite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elite
tags:
- Company
- Artificial Intelligence
- Voice Agents
- Healthcare
- Patient Communication
- Scheduling
- Y Combinator
website: https://elitecompany.co/
---
