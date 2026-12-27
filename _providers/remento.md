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
- description: Remento provides a platform for families to preserve and share stories, photos, and memories.
  name: Remento API
  slug: remento-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/remento/plans/remento-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/remento-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/remento/llms/remento-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remento-llms.txt
- group: auth
  href: https://artifacts.apis.io/remento/well-known/remento-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/remento-help-security.txt
- group: agent
  href: https://artifacts.apis.io/remento/well-known/remento-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/remento-well-known.yml
- group: other
  href: https://artifacts.apis.io/remento/hosts/remento-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/remento-hosts.yml
- group: other
  href: https://artifacts.apis.io/remento/vendors/remento-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/remento-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.remento.co/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.remento.co/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.remento.co/policies/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://help.remento.co/en/articles/8734098-getting-started-as-a-host
- group: docs
  title: ''
  type: Documentation
  url: https://help.remento.co/
- group: auth
  href: https://artifacts.apis.io/remento/security/remento-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remento-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.remento.co
coverage:
  checked: '2026-12-21'
  detail: Docs are public but no machine‑readable OpenAPI, GraphQL, AsyncAPI or gRPC spec was found.
  evidence:
  - status: 200
    url: https://help.remento.co/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Remento provides a platform that helps families preserve and share their stories, photos, and memories in a beautifully crafted life‑story book. Featured on Shark Tank, the service guides users through creating a personalized narrative, offering templates, design tools, and professional printing. It aims to keep family heritage alive for future generations, emphasizing ease of use, high‑quality production, and emotional connection.
image: https://www.remento.co/cdn/webflow/62d8110cd6b0954a89c7d41c/6549939fee2b65fa90857b74_opengraph.jpg
layout: provider
modified: '2026-12-20'
name: Remento
nav: Providers
network: true
overview: 'Remento is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Keepsake Books, Voice Recording, Family Storytelling, Hardcover Book, and Speech-to-Story.


  Remento''s developer surface includes support, getting-started guide, documentation, and 10 more developer resources.'
plans:
- name: Remento Plans Pricing
  plan_count: 2
  slug: remento-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remento Domain Security
  slug: remento-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: remento
tags:
- Keepsake Books
- Voice Recording
- Family Storytelling
- Hardcover Book
- Speech-to-Story
- Gifts
website: https://www.remento.co
---
