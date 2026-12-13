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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/easop/hosts/easop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/easop-hosts.yml
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/remote-com/
- group: company
  title: ''
  type: Blog
  url: https://www.easop.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.easop.com/?Source=Website
- group: operate
  title: ''
  type: Support
  url: mailto:info@easop.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.easop.com/terms/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.easop.com/terms/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://easop.crew.work/jobs
- group: auth
  href: https://artifacts.apis.io/easop/security/easop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easop-domain-security.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.easop.com/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Easop is a global equity compensation platform that helps startups and growing companies award and manage employee stock options and equity incentives across 70+ countries. It automates the legal workflows, board consents, country-specific tax and regulatory compliance, and employee education required to grant equity to international teams, and offers equity projection and compensation-grid planning plus integrations with cap-table tools such as Carta and Pulley. Easop was acquired by Remote in 2024. This API Evangelist profile was surfaced as a Partech portfolio company; Easop is a business SaaS application and publishes no public developer API, documentation, SDKs, or well-known discovery surface as of this enrichment pass.
image: https://cdn.prod.website-files.com/63175aecdabe235dfdba67d2/64f6f583b8c131d29783673e_easop-og.png
layout: provider
modified: '2026-07-18'
name: Easop
nav: Providers
network: true
overview: 'Easop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, Equity Compensation, Stock Options, and Human Resources.


  Easop''s developer surface includes engineering blog, signup flow, support, and 6 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 18.8
      score: 7.8
      weight: 0.15
    base: 10.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 22.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 7.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/easop/easop-2026-07-25T212709.png
security:
- kind: domain-security
  name: Easop Domain Security
  slug: easop-domain-security
  summary_line: DMARC
slug: easop
tags:
- Company
- Applicative Saas
- Equity Compensation
- Stock Options
- Human Resources
- Legal Operations
- Global Compliance
- Cap Table
---
