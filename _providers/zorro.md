---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/zorro/llms/zorro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zorro-llms.txt
- group: auth
  href: https://artifacts.apis.io/zorro/well-known/zorro-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zorro-help-security.txt
- group: agent
  href: https://artifacts.apis.io/zorro/well-known/zorro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zorro-well-known.yml
- group: other
  href: https://artifacts.apis.io/zorro/hosts/zorro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zorro-hosts.yml
- group: build
  href: https://artifacts.apis.io/zorro/integrations/zorro-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zorro-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zorro/vendors/zorro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zorro-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.myzorro.co/en/
- group: company
  title: ''
  type: Newsroom
  url: https://www.myzorro.co/resources/category/press
- group: start
  title: ''
  type: GettingStarted
  url: https://help.myzorro.co/en/articles/9924659-company-account-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.myzorro.co/
- group: auth
  href: https://artifacts.apis.io/zorro/security/zorro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zorro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.myzorro.co/
- group: company
  title: ''
  type: About
  url: https://www.myzorro.co/about
- group: operate
  title: ''
  type: Contact
  url: https://www.myzorro.co/contact
- group: company
  title: ''
  type: Blog
  url: https://www.myzorro.co/resources/category/blog
- group: start
  title: ''
  type: Demo
  url: https://www.myzorro.co/get-a-demo
- group: company
  title: ''
  type: Careers
  url: https://www.myzorro.co/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myzorro.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myzorro.co/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/myzorrotech/
- group: other
  title: ''
  type: X
  url: https://x.com/zorro_co
created: '2026-12-01'
description: Zorro (myzorro.co) is a New York-based health benefits technology company that provides an AI-powered ICHRA (Individual Coverage Health Reimbursement Arrangement) and CHOICE arrangement platform. Its end-to-end solution serves employers, employees and benefits brokers, helping employers allocate cost-effective health benefits budgets while giving employees personalized individual coverage, with plan search, quoting, enrollment and ongoing support. Zorro is a privately held company whose shares are listed on Nasdaq Private Market; no public developer API or API documentation was found on its website.
image: https://www.myzorro.co/api/media/file/website%20meta%20image.png
layout: provider
modified: '2026-12-01'
name: Zorro
nav: Providers
network: true
overview: 'Zorro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Benefits, ICHRA, and Employee Benefits.


  Zorro''s developer surface includes support, getting-started guide, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Zorro Plans Pricing
  plan_count: 0
  slug: zorro-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Zorro Rate Limits
  slug: zorro-rate-limits
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 12.1
      score: 17.2
      weight: 0.15
    base: 17.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.77
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zorro Domain Security
  slug: zorro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zorro
tags:
- Company
- Healthcare
- Health Benefits
- ICHRA
- Employee Benefits
- Insurance
- Human Resources
website: https://www.myzorro.co/
---
