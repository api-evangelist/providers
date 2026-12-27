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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/veera-health/llms/veera-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veera-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/veera-health/well-known/veera-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veera-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/veera-health/hosts/veera-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/veera-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/veera-health/vendors/veera-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/veera-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/veera-health/security/veera-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veera-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veerahealth.com/
- group: start
  title: ''
  type: Login
  url: https://portal.veerahealth.com/
- group: company
  title: ''
  type: Blog
  url: https://veerahealth.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://veerahealth.com/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veerahealth.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veerahealth.com/policies/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/veerahealth
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://veerahealth.com/policies/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Every machine surface on veerahealth.com (the /api/graphql Storefront endpoint, the /api/mcp and UCP MCP service at qn1zww-sk.myshopify.com, and an oauth-protected-resource naming shopify.com as its authorization server) is Shopify's platform running under the store's hostname, while portal.veerahealth.com is only a patient OTP login and the company publishes no API, docs or contract of its own.
  evidence:
  - status: 200
    url: https://veerahealth.com/.well-known/ucp
  - status: 200
    url: https://veerahealth.com/.well-known/oauth-protected-resource
  - status: 200
    url: https://portal.veerahealth.com/
  - status: 404
    url: https://veerahealth.com/api
  reason: tenant-only
  state: none
created: '2026-12-24'
description: Veera Health is an India-based women's health brand, founded by sisters Shobhita and Shashwata and backed by Y Combinator, that sells evidence-backed supplements and dietician-led programmes for PCOS, weight loss, skin and hormonal health, paired with an AI app, through its own online store. Its clinical results on PCOS were published by the American Society for Reproductive Medicine. The company publishes no developer API; its storefront runs on Shopify.
image: https://veerahealth.com/cdn/shop/files/Logo_New-01_3.png?height=628&pad_color=ffffff&v=1762771386&width=1200
layout: provider
modified: '2026-12-24'
name: Veera Health
nav: Providers
network: true
overview: 'Veera Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Women''s Health, PCOS, and Wellness.


  Veera Health''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: Veera Health Plans Pricing
  plan_count: 0
  slug: veera-health-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Veera Health Rate Limits
  slug: veera-health-rate-limits
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Veera Health Domain Security
  slug: veera-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: veera-health
tags:
- Company
- Healthcare
- Women's Health
- PCOS
- Wellness
- Supplements
- E-Commerce
- India
website: https://veerahealth.com/
---
