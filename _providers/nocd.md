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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/nocd/security/nocd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nocd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.treatmyocd.com/
- group: company
  title: ''
  type: Blog
  url: https://www.treatmyocd.com/learn/blog
- group: operate
  title: ''
  type: Support
  url: https://www.treatmyocd.com/about-us/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.treatmyocd.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.treatmyocd.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.treatmyocd.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/treatmyocd
- group: company
  title: ''
  type: About
  url: https://www.treatmyocd.com/about-us/our-story
- group: company
  title: ''
  type: Careers
  url: https://www.treatmyocd.com/about-us/careers
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/nocd_stock/
- group: agent
  href: https://artifacts.apis.io/nocd/llms/nocd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nocd-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nocd/terms/nocd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nocd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nocd/privacy/nocd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nocd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nocd/eligibility/nocd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nocd-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nocd/data-license/nocd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nocd-data-license.yml
coverage:
  checked: '2026-08-04'
  detail: NOCD ships a consumer teletherapy app; its backend at api.treatmyocd.com answers a plain-text 404 for /openapi.json, /openapi.yaml and /docs and 302s every other path to the marketing site, and there is no developer.treatmyocd.com (NXDOMAIN) or developer section anywhere on treatmyocd.com.
  evidence:
  - status: 404
    url: https://api.treatmyocd.com/openapi.json
  - status: 302
    url: https://api.treatmyocd.com/.well-known/agent-card.json
  - status: 404
    url: https://www.treatmyocd.com/llms.txt
  - status: 404
    url: https://docs.treatmyocd.com/
  reason: no-developer-program
  state: none
created: '2026-08-04'
description: NOCD is a virtual mental-health provider specializing in the treatment of obsessive-compulsive disorder. Through its web and mobile applications the company matches members with licensed therapists trained in Exposure and Response Prevention (ERP) therapy, delivers live video sessions, and provides between-session messaging, a peer community, and in-app therapeutic tools. NOCD is in-network with a large number of US health plans and serves children, adolescents, and adults. The product is delivered as an end-user clinical service — the company operates a private mobile/web application backend at api.treatmyocd.com but publishes no public developer program, API reference, or machine-readable specification.
image: https://www.treatmyocd.com/images/meta-image.png
layout: provider
modified: '2026-08-04'
name: NOCD
nav: Providers
network: true
overview: 'NOCD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Mental Health, Telehealth, and Digital Health.


  NOCD''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nocd/nocd-2026-08-07T185408.png
security:
- kind: domain-security
  name: NOCD Domain Security
  slug: nocd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nocd
tags:
- Company
- Healthcare
- Mental Health
- Telehealth
- Digital Health
- Therapy
- Behavioral Health
- Consumer Applications
website: https://www.treatmyocd.com/
---
