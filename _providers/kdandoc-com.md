---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
api_count: 1
apis:
- description: API for Kdan Office services providing PDF and Office document handling.
  name: Kdan Office API
  slug: kdan-office
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/kdandoc-com/plans/kdandoc-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kdandoc-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/kdandoc-com/llms/kdandoc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kdandoc-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kdandoc-com/hosts/kdandoc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kdandoc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kdandoc-com/vendors/kdandoc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kdandoc-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/kdandoc-com/packages/kdandoc-com-packages.yml
  title: ''
  type: SDKs
  url: packages/kdandoc-com-packages.yml
- group: build
  href: https://artifacts.apis.io/kdandoc-com/packages/kdandoc-com-packages.yml
  title: ''
  type: Packages
  url: packages/kdandoc-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.kdandoc.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://kdan-office.kdandoc.com/pricing
- group: auth
  href: https://artifacts.apis.io/kdandoc-com/security/kdandoc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kdandoc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kdandoc.com/
- group: company
  title: ''
  type: Blog
  url: https://pdf-reader.kdandoc.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.kdanmobile.com/hc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kdandoc.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kdandoc.com/privacy-policy
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 200
    url: https://kdan-office.kdandoc.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: KDAN Document provides document digitization solutions for businesses, offering PDF and Office tools that enable seamless cross-device functionality, flexible pricing plans, and efficient workflow automation. Their platform helps companies convert, manage, and collaborate on documents, enhancing productivity and reducing manual handling of paper files.
image: https://www.kdandoc.com/images/open-graph/og-landing.png
layout: provider
modified: '2026-11-13'
name: KDAN Document
nav: Providers
network: true
overview: 'KDAN Document is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Document Management, AI Document Analysis, Enterprise Licensing, Office Compatibility, and Business Software.


  KDAN Document''s developer surface includes pricing, engineering blog, support, and 11 more developer resources.'
plans:
- name: KDAN Document Plans Pricing
  plan_count: 3
  slug: kdandoc-com-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 15.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: KDAN Document Domain Security
  slug: kdandoc-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kdandoc-com
tags:
- Document Management
- AI Document Analysis
- Enterprise Licensing
- Office Compatibility
- Business Software
website: https://kdandoc.com/
---
