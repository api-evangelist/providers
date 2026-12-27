---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/checkmk/plans/checkmk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checkmk-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.checkmk.com/
- group: auth
  title: ''
  type: Security
  url: https://checkmk.com/responsible-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/checkmk/well-known/checkmk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/checkmk-security.txt
- group: agent
  href: https://artifacts.apis.io/checkmk/well-known/checkmk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/checkmk-well-known.yml
- group: other
  href: https://artifacts.apis.io/checkmk/hosts/checkmk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/checkmk-hosts.yml
- group: build
  href: https://artifacts.apis.io/checkmk/packages/checkmk-packages.yml
  title: ''
  type: SDKs
  url: packages/checkmk-packages.yml
- group: build
  href: https://artifacts.apis.io/checkmk/packages/checkmk-packages.yml
  title: ''
  type: Packages
  url: packages/checkmk-packages.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://checkmk.com/product/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://checkmk.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://checkmk.com/company/newsroom
- group: start
  title: ''
  type: GettingStarted
  url: https://checkmk.com/community/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://checkmk.com/product/release-notes/2-5-0
- group: auth
  href: https://artifacts.apis.io/checkmk/security/checkmk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/checkmk-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/checkmk/security/checkmk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/checkmk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/checkmk/security/checkmk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkmk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://checkmk.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.checkmk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://checkmk.com/download
- group: commercial
  title: ''
  type: Pricing
  url: https://checkmk.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://checkmk.com/support
- group: company
  title: ''
  type: Blog
  url: https://checkmk.com/blog
- group: other
  href: https://artifacts.apis.io/checkmk/privacy/checkmk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/checkmk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/checkmk/compliance/checkmk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/checkmk-compliance.yml
coverage:
  checked: '2026-10-28'
  detail: Documentation is provided as HTML pages without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://docs.checkmk.com/latest/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Checkmk provides a full‑stack monitoring and observability platform for hybrid IT environments, supporting both cloud‑native and on‑premises infrastructures. It offers self‑hosted and SaaS editions, integrates with tools like ServiceNow, Jira, and Slack, and exposes flexible APIs for data extraction and automation. The platform includes AI‑assisted root‑cause analysis, extensive dashboards, and a marketplace of plug‑ins for diverse monitoring needs.
image: https://checkmk.com/packages/tribe29_core/themes/checkmk/images/share_image.png
layout: provider
modified: '2026-10-28'
name: Checkmk
nav: Providers
network: true
overview: 'Checkmk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Observability, IT Infrastructure, Open Source, and Software-as-a-Service.


  Checkmk''s developer surface includes getting-started guide, changelog, documentation, pricing, support, engineering blog, and 18 more developer resources.'
plans:
- name: Checkmk Plans Pricing
  plan_count: 5
  slug: checkmk-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 29.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.44
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 60.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/checkmk/checkmk-2026-11-03T123928.png
security:
- kind: domain-security
  name: Checkmk Domain Security
  slug: checkmk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Checkmk Vulnerability Disclosure
  slug: checkmk-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Checkmk Trust Center
  slug: checkmk-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: checkmk
tags:
- Monitoring
- Observability
- IT Infrastructure
- Open Source
- Software-as-a-Service
website: https://checkmk.com/
---
