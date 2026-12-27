---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/speedy-labs/llms/speedy-labs-blog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/speedy-labs-blog-llms.txt
- group: auth
  title: ''
  type: Compliance
  url: https://www.speedylabs.ai/security
- group: design
  href: https://artifacts.apis.io/speedy-labs/lifecycle/speedy-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/speedy-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/speedy-labs/conformance/speedy-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/speedy-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/speedy-labs/llms/speedy-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/speedy-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/speedy-labs/hosts/speedy-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/speedy-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/speedy-labs/integrations/speedy-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/speedy-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/speedy-labs/vendors/speedy-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/speedy-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/speedy-labs/security/speedy-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/speedy-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/speedy-labs/security/speedy-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speedy-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://speedylabs.ai/
- group: company
  title: ''
  type: Blog
  url: https://blog.speedylabs.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.speedylabs.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.speedylabs.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://www.speedylabs.ai/contact
- group: start
  title: ''
  type: Login
  url: https://app.speedylabs.ai/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/speedy-labs-inc
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.speedylabs.ai/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.speedylabs.ai/security
coverage:
  checked: '2026-12-23'
  detail: speedylabs.ai sells a rebate-reconciliation application that ingests customer ERP exports over SFTP, an unspecified API or a warehouse share, but its sitemap and llms.txt list no developer docs, /docs and /pricing return 404, and app.speedylabs.ai redirects straight to a customer login.
  evidence:
  - status: 200
    url: https://www.speedylabs.ai/sitemap.xml
  - status: 404
    url: https://www.speedylabs.ai/docs
  - status: 200
    url: https://app.speedylabs.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Speedy Labs offers rebate management software that helps foodservice distributors, buying groups, and manufacturers track, reconcile, and collect rebate dollars. The platform integrates with existing ERP systems via SFTP, API, or warehouse share and provides GL‑ready exports, role‑based access, and SOC 2 Type II security. It is positioned for enterprises seeking to modernize rebate subledger operations without replacing current systems.
image: https://www.speedylabs.ai/og-image.png
layout: provider
modified: '2026-12-23'
name: Speedy Labs
nav: Providers
network: true
overview: 'Speedy Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Rebate Management, Food Service, Distributor, Buying Groups, and Manufacturer.


  Speedy Labs'' developer surface includes engineering blog, support, and 17 more developer resources.'
plans:
- name: Speedy Labs Plans Pricing
  plan_count: 0
  slug: speedy-labs-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Speedy Labs Rate Limits
  slug: speedy-labs-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 17.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Speedy Labs Domain Security
  slug: speedy-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Speedy Labs Trust Center
  slug: speedy-labs-trust-center
  summary_line: SOC 2
slug: speedy-labs
tags:
- Rebate Management
- Food Service
- Distributor
- Buying Groups
- Manufacturer
- ERP Integration
website: https://speedylabs.ai/
---
