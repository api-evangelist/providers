---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 1
apis:
- description: Developer portal for Magnolia DXP providing API documentation and resources.
  name: Magnolia DXP API
  slug: magnolia-dxp-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/magnolia-cms-com/plans/magnolia-cms-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magnolia-cms-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.magnolia-cms.com/
- group: agent
  href: https://artifacts.apis.io/magnolia-cms-com/llms/magnolia-cms-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magnolia-cms-com-llms.txt
- group: other
  href: https://artifacts.apis.io/magnolia-cms-com/hosts/magnolia-cms-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magnolia-cms-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/magnolia-cms-com/vendors/magnolia-cms-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magnolia-cms-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.magnolia-cms.com/legal/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.magnolia-cms.com/get-started/pricing.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.magnolia-cms.com/get-started/demo.html
- group: company
  title: ''
  type: Blog
  url: https://www.magnolia-cms.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.magnolia-cms.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/magnolia-cms
- group: auth
  href: https://artifacts.apis.io/magnolia-cms-com/security/magnolia-cms-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/magnolia-cms-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/magnolia-cms-com/security/magnolia-cms-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magnolia-cms-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magnolia-cms.com/
coverage:
  checked: '2026-11-16'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://dev.magnolia-cms.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Magnolia provides an agentic digital experience platform (DXP) that unifies content management, AI-driven personalization, asset management, and multi‑channel delivery. Designed for global enterprises, it enables marketers to launch experiences quickly while IT maintains governance, compliance, and integration with existing systems. The platform supports headless CMS use cases, cloud deployment, and AI model integration, offering tools for analytics, optimization, and automation across industries such as banking, manufacturing, and retail.
image: https://www.magnolia-cms.com/.imaging/mte/corpweb2021/1200x628/dam/platform/home-june-2026/Home-meta_1x.webp/jcr:content/Home%20meta.webp
layout: provider
modified: '2026-11-16'
name: Magnolia DXP
nav: Providers
network: true
overview: 'Magnolia DXP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DXP, Content Management, Artificial Intelligence, and Enterprise.


  Magnolia DXP''s developer surface includes pricing, getting-started guide, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: Magnolia DXP Plans Pricing
  plan_count: 2
  slug: magnolia-cms-com-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 19.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.67
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/magnolia-cms-com/magnolia-cms-com-2026-12-08T225745.png
security:
- kind: domain-security
  name: Magnolia DXP Domain Security
  slug: magnolia-cms-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Magnolia DXP Trust Center
  slug: magnolia-cms-com-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: magnolia-cms-com
tags:
- Company
- DXP
- Content Management
- Artificial Intelligence
- Enterprise
website: https://magnolia-cms.com/
---
