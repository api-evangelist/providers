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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bridgecore API enables programmatic access to automation workflows and integrations. Documentation is available at the Bridgecore docs site.
  name: Bridgecore API
  slug: bridgecore-api
artifact_total: 2
common:
- group: docs
  title: ''
  type: Documentation
  url: https://usebridgecore.com/docs/box-upload-to-gmail.html
- group: agent
  href: https://artifacts.apis.io/usebridgecore-com/llms/usebridgecore-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usebridgecore-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/usebridgecore-com/well-known/usebridgecore-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usebridgecore-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usebridgecore-com/hosts/usebridgecore-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usebridgecore-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usebridgecore-com/vendors/usebridgecore-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usebridgecore-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usebridgecore.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usebridgecore.com/terms.html
- group: auth
  href: https://artifacts.apis.io/usebridgecore-com/security/usebridgecore-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usebridgecore-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usebridgecore.com/
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://usebridgecore.com/docs/box-upload-to-gmail.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Bridgecore provides a platform that connects various SaaS applications, enabling automated data flows and integrations between services such as Gmail, Google Drive, Slack, Typeform, Shopify, GitHub, and more. Users can set up triggers and actions to move information across tools without writing code, leveraging pre-built templates and customizable workflows. The service focuses on ease of use, security, and scalability for both individual and enterprise customers, offering a web-based dashboard and API access for advanced automation scenarios.
layout: provider
modified: '2026-11-27'
name: Bridgecore
nav: Providers
network: true
overview: 'Bridgecore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Automation, Software-as-a-Service, and Workflows.


  Bridgecore''s developer surface includes documentation and 8 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 71.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bridgecore Domain Security
  slug: usebridgecore-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: usebridgecore-com
tags:
- Company
- Integration
- Automation
- Software-as-a-Service
- Workflows
website: https://usebridgecore.com/
---
