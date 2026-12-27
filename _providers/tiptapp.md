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
- group: design
  href: https://artifacts.apis.io/tiptapp/conformance/tiptapp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tiptapp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tiptapp/llms/tiptapp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiptapp-llms.txt
- group: auth
  href: https://artifacts.apis.io/tiptapp/well-known/tiptapp-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tiptapp-help-security.txt
- group: agent
  href: https://artifacts.apis.io/tiptapp/well-known/tiptapp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tiptapp-well-known.yml
- group: other
  href: https://artifacts.apis.io/tiptapp/hosts/tiptapp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tiptapp-hosts.yml
- group: other
  href: https://artifacts.apis.io/tiptapp/vendors/tiptapp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tiptapp-vendors.yml
- group: build
  href: https://artifacts.apis.io/tiptapp/packages/tiptapp-packages.yml
  title: ''
  type: SDKs
  url: packages/tiptapp-packages.yml
- group: build
  href: https://artifacts.apis.io/tiptapp/packages/tiptapp-packages.yml
  title: ''
  type: Packages
  url: packages/tiptapp-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tiptapp
- group: auth
  href: https://artifacts.apis.io/tiptapp/security/tiptapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiptapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tiptapp.com/
- group: company
  title: ''
  type: Blog
  url: https://tiptapp.com/en-gb/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.tiptapp.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tiptapp.com/en-gb/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tiptapp.com/en-gb/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://help.tiptapp.com/en/
- group: commercial
  href: https://artifacts.apis.io/tiptapp/terms/tiptapp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tiptapp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tiptapp/privacy/tiptapp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tiptapp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tiptapp/eligibility/tiptapp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tiptapp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tiptapp/ai-preferences/tiptapp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tiptapp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tiptapp/data-license/tiptapp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tiptapp-data-license.yml
coverage:
  checked: '2026-10-15'
  detail: Documentation at https://help.tiptapp.com/en/ provides no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://help.tiptapp.com/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-15'
description: Tiptapp provides an on-demand platform for moving, delivery, and recycling services across multiple European markets. Users can schedule moves, request shopping assistance, arrange item removal and recycling, and even give away items through the app. The service emphasizes safety, sustainability, and circular economy principles, supporting cities and promoting reuse of goods.
image: https://a.storyblok.com/f/198708/720x378/0131e135cb/default-og-image.jpg/m/1200x0
layout: provider
modified: '2026-10-15'
name: Tiptapp
nav: Providers
network: true
overview: 'Tiptapp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Moving, Delivery, Recycling, and Sustainability.


  Tiptapp''s developer surface includes engineering blog, documentation, support, and 18 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 21.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.56
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 22.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tiptapp/tiptapp-2026-11-03T144810.png
security:
- kind: domain-security
  name: Tiptapp Domain Security
  slug: tiptapp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tiptapp
tags:
- Company
- Moving
- Delivery
- Recycling
- Sustainability
website: https://tiptapp.com/
---
