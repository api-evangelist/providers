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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/sigmaos/plans/sigmaos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sigmaos-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sigmaos/hosts/sigmaos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sigmaos-hosts.yml
- group: other
  href: https://artifacts.apis.io/sigmaos/vendors/sigmaos-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sigmaos-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sigmaos/security/sigmaos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigmaos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sigmaos.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sigmaos.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://sigmaos.com/download
- group: company
  title: ''
  type: Blog
  url: https://sigmaos.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sigmaos.com/release-notes
- group: operate
  title: ''
  type: Support
  url: https://docs.sigmaos.com/common-questions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.sigmaos.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.sigmaos.com/terms-conditions
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docs.sigmaos.com/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sigmaos
coverage:
  checked: '2026-12-23'
  detail: SigmaOS ships a consumer macOS browser whose docs.sigmaos.com covers only end-user tutorials, FAQs and legal pages; api.sigmaos.com returns 404 and no OpenAPI, GraphQL, MCP, llms.txt or agent card was found on any of its hosts.
  evidence:
  - status: 200
    url: https://docs.sigmaos.com/
  - status: 404
    url: https://api.sigmaos.com/
  - status: 404
    url: https://docs.sigmaos.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: SigmaOS is a macOS web browser built on Apple's WebKit engine, organizing tabs into workspaces with split screen, lazy search, page snoozing, a built-in ad blocker, Chrome extension support and Airis, an AI assistant built on its A1Kit AI browser engine. Operated by SigmaOS Inc. (registered in England and Wales) and backed by Y Combinator, it sells free, Personal Pro and Personal Max memberships. SigmaOS publishes end-user documentation but no public developer API.
image: https://framerusercontent.com/images/SOM9KzHNL7z093cvLPoBu02cfo.png
layout: provider
modified: '2026-12-23'
name: SigmaOS
nav: Providers
network: true
overview: 'SigmaOS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Browser, AI Assistant, macOS, Web Kit, and SwiftUI.


  SigmaOS''s developer surface includes documentation, getting-started guide, engineering blog, changelog, support, and 9 more developer resources.'
plans:
- name: SigmaOS Plans Pricing
  plan_count: 3
  slug: sigmaos-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 17.9
      score: 13.3
      weight: 0.15
    base: 20.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.09
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SigmaOS Domain Security
  slug: sigmaos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sigmaos
tags:
- Browser
- AI Assistant
- macOS
- Web Kit
- SwiftUI
website: https://www.sigmaos.com
---
