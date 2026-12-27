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
api_count: 1
apis:
- description: PagerTree provides an incident management platform with APIs for managing on‑call schedules, alerts, and integrations. Documentation is hosted at the /docs/ site.
  name: PagerTree API
  slug: pagertree-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://pagertree.com/security
- group: agent
  href: https://artifacts.apis.io/pagertree/llms/pagertree-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagertree-llms.txt
- group: other
  href: https://artifacts.apis.io/pagertree/hosts/pagertree-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagertree-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagertree/vendors/pagertree-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagertree-vendors.yml
- group: build
  href: https://artifacts.apis.io/pagertree/packages/pagertree-packages.yml
  title: ''
  type: SDKs
  url: packages/pagertree-packages.yml
- group: build
  href: https://artifacts.apis.io/pagertree/packages/pagertree-packages.yml
  title: ''
  type: Packages
  url: packages/pagertree-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pagertree.com/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pagertree.com/
- group: auth
  title: ''
  type: Security
  url: https://pagertree.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pagertree.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://pagertree.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.pagertree.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PagerTree
- group: company
  title: ''
  type: Blog
  url: https://pagertree.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://pagertree.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pagertree.com/
- group: auth
  href: https://artifacts.apis.io/pagertree/security/pagertree-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pagertree-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pagertree/security/pagertree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagertree-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pagertree.com/
- group: commercial
  href: https://artifacts.apis.io/pagertree/terms/pagertree-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pagertree-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pagertree/privacy/pagertree-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pagertree-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pagertree/compliance/pagertree-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pagertree-compliance.yml
- group: other
  href: https://artifacts.apis.io/pagertree/eligibility/pagertree-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pagertree-eligibility.yml
coverage:
  checked: '2026-10-27'
  detail: Documentation is served via Docusaurus with a JavaScript‑rendered site, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://pagertree.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: PagerTree provides an incident management platform that aggregates alerts from various monitoring tools and routes them to on‑call responders via multiple channels such as email, SMS, phone, and mobile push. The service offers customizable escalation policies, integrations with popular services like PagerDuty, Opsgenie, Slack, and supports webhook endpoints for automated incident creation. It aims to improve reliability and response times for engineering teams handling production incidents.
image: https://pagertree.com/lib_yteZXpJQdUuJWoOB/kjk5nze8tj0eenxe.svg?w=1200&h=630&fit=crop
layout: provider
modified: '2026-10-26'
name: PagerTree
nav: Providers
network: true
overview: 'PagerTree is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  PagerTree''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 39
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 28.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.6
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 28.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pagertree/pagertree-2026-11-03T140849.png
security:
- kind: domain-security
  name: PagerTree Domain Security
  slug: pagertree-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: PagerTree Trust Center
  slug: pagertree-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: pagertree
tags:
- Company
website: https://pagertree.com/
---
