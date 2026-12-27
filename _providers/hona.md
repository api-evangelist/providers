---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Customer-facing Hona API key that a law firm generates in the Hona app (Company Settings > Integrations > Hona) to connect its case management system to Hona through Zapier. Hona publishes no API refe
  name: Hona API
  slug: hona-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/hona/authentication/hona-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hona-authentication.yml
- group: agent
  href: https://artifacts.apis.io/hona/llms/hona-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hona-llms.txt
- group: auth
  href: https://artifacts.apis.io/hona/well-known/hona-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hona-support-security.txt
- group: agent
  href: https://artifacts.apis.io/hona/well-known/hona-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hona-well-known.yml
- group: other
  href: https://artifacts.apis.io/hona/hosts/hona-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hona-hosts.yml
- group: build
  href: https://artifacts.apis.io/hona/integrations/hona-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hona-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hona/vendors/hona-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hona-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.hona.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://support.hona.com/en/articles/12525706-getting-started-your-hona-org
- group: auth
  href: https://artifacts.apis.io/hona/security/hona-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hona-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hona.com
- group: company
  title: ''
  type: Blog
  url: https://www.hona.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.hona.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hona.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hona.com/terms-and-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/honasoftware/
- group: other
  title: ''
  type: X
  url: https://x.com/honalegal
created: '2026-12-16'
description: 'Hona is a legal-tech company founded in 2021 in Orem, Utah by Matt McClellan and Josh Christensen and backed by Y Combinator (W23). It builds client communication, AI case agent and settlement disbursement software for law firms, primarily personal injury practices: Lia, its AI case manager, follows up with clients, tracks medical appointments and flags treatment gaps, alongside two-way messaging, automated case-status updates, drip campaigns and branded client apps. Hona works as the client-facing layer on top of case management systems such as Filevine, Clio, Litify, CasePeer, MyCase and SmartAdvocate. No public developer API is advertised on its site.'
image: https://cdn.prod.website-files.com/657bdb51ea28797da97dfd44/6a5eb7beca4eacf8bb72bce7_hona-og-lia.png
layout: provider
modified: '2026-12-16'
name: Hona
nav: Providers
network: true
overview: 'Hona is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Personal Injury, Law Firms, and Client Communication.


  Hona''s developer surface includes authentication, documentation, getting-started guide, engineering blog, support, and 12 more developer resources.'
plans:
- name: Hona Plans Pricing
  plan_count: 0
  slug: hona-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Hona Rate Limits
  slug: hona-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 20.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.93
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.2
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hona Authentication
  slug: hona-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hona Domain Security
  slug: hona-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hona
tags:
- Company
- Legal Tech
- Personal Injury
- Law Firms
- Client Communication
- Artificial Intelligence
- Case Management
- Messaging
website: https://www.hona.com
---
