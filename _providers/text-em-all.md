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
  band: agent-aware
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for high‑volume messaging integration, requiring request for access.
  name: Text-Em-All API
  slug: text-em-all-api-2
- description: 'Call-Em-All, Inc. API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Call-Em-All, Inc. API
  slug: text-em-all-api
artifact_total: 6
asyncapis:
- description: ''
  name: Text Em All Webhooks
  slug: text-em-all-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/text-em-all/plans/text-em-all-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/text-em-all-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/text-em-all/rules/text-em-all-rules.yml
  title: ''
  type: Spectral
  url: rules/text-em-all-rules.yml
- group: design
  href: https://artifacts.apis.io/text-em-all/vocabulary/text-em-all-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/text-em-all-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/text-em-all/asyncapi/text-em-all-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/text-em-all-webhooks.yml
- group: design
  href: https://artifacts.apis.io/text-em-all/conformance/text-em-all-conformance.yml
  title: ''
  type: Conformance
  url: conformance/text-em-all-conformance.yml
- group: agent
  href: https://artifacts.apis.io/text-em-all/llms/text-em-all-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/text-em-all-llms.txt
- group: other
  href: https://artifacts.apis.io/text-em-all/hosts/text-em-all-hosts.yml
  title: ''
  type: Hosts
  url: hosts/text-em-all-hosts.yml
- group: other
  href: https://artifacts.apis.io/text-em-all/vendors/text-em-all-vendors.yml
  title: ''
  type: Vendors
  url: vendors/text-em-all-vendors.yml
- group: build
  href: https://artifacts.apis.io/text-em-all/packages/text-em-all-packages.yml
  title: ''
  type: SDKs
  url: packages/text-em-all-packages.yml
- group: build
  href: https://artifacts.apis.io/text-em-all/packages/text-em-all-packages.yml
  title: ''
  type: Packages
  url: packages/text-em-all-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.text-em-all.com/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.text-em-all.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.text-em-all.com
- group: start
  title: ''
  type: SignUp
  url: https://www.text-em-all.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.text-em-all.com/legal/privacypolicy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.text-em-all.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.text-em-all.com/newsroom
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.text-em-all.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.text-em-all.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.text-em-all.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.text-em-all.com/
- group: auth
  href: https://artifacts.apis.io/text-em-all/security/text-em-all-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/text-em-all-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://text-em-all.com/
created: '2026-11-16'
description: Call-Em-All, Inc. provides SMS marketing, mass texting, automated calling, and RCS business messaging solutions for organizations across various industries. Founded in 2005, the employee‑owned company focuses on reliable communication tools, offering APIs for integration, customizable templates, and a secure platform to deliver messages that matter.
image: https://www.text-em-all.com/hubfs/TEA-logo-200px.png
layout: provider
modified: '2026-11-16'
name: Call-Em-All, Inc.
nav: Providers
network: true
overview: 'Call-Em-All, Inc. is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include SMS, Marketing, Communications, Employee-Owned, and Company.


  The Call-Em-All, Inc. catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Call-Em-All, Inc.''s developer surface includes support, signup flow, pricing, changelog, engineering blog, documentation, and 17 more developer resources.'
plans:
- name: Call-Em-All, Inc. Plans Pricing
  plan_count: 3
  slug: text-em-all-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Call-Em-All, Inc. API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: text-em-all-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 20.4
      score: 14.1
      weight: 0.15
    base: 37.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.26
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 17.8
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 35.7
  previous_composite: 36.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Call-Em-All, Inc. Domain Security
  slug: text-em-all-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: text-em-all
tags:
- SMS
- Marketing
- Communications
- Employee-Owned
- Company
website: https://text-em-all.com/
---
