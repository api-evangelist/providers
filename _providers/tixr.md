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
api_count: 1
apis:
- description: 'Tixr''s platform API and webhooks, which Tixr says let event organizers pull real-time event and fan data into CRMs, analytics tools and custom integrations. The reference lives on the Tixr Developers '
  name: Tixr API
  slug: tixr-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/tixr/llms/tixr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tixr-llms.txt
- group: auth
  href: https://artifacts.apis.io/tixr/well-known/tixr-clientsupport-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tixr-clientsupport-security.txt
- group: agent
  href: https://artifacts.apis.io/tixr/well-known/tixr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tixr-well-known.yml
- group: other
  href: https://artifacts.apis.io/tixr/hosts/tixr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tixr-hosts.yml
- group: build
  href: https://artifacts.apis.io/tixr/integrations/tixr-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tixr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tixr/vendors/tixr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tixr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tixr/security/tixr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tixr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tixr.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tixr.com/
- group: company
  title: ''
  type: Blog
  url: https://creators.tixr.com/news
- group: operate
  title: ''
  type: Support
  url: https://clientsupport.tixr.com/en/
- group: company
  title: ''
  type: Careers
  url: https://careers.tixr.com/
- group: start
  title: ''
  type: Login
  url: https://studio.tixr.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://creators.tixr.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://creators.tixr.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tixr
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tixr/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/tixr_
coverage:
  checked: '2026-12-25'
  detail: The Tixr Developers Hub at docs.tixr.com 302-redirects every path (including /openapi.json and /llms.txt) to a password page whose only link is an admin/editor login, so no contract, base URL or reference is readable; github.com/tixr has no public repos, and api.tixr.com (not documented, inferred) only 301s to www.tixr.com/groups/api/, which answers 403.
  evidence:
  - status: 302
    url: https://docs.tixr.com/
  - status: 302
    url: https://docs.tixr.com/openapi.json
  - status: 302
    url: https://docs.tixr.com/llms.txt
  - status: 403
    url: https://www.tixr.com/groups/api/
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Tixr is a live-event ticketing and commerce platform used by music, sports and culture event organizers. Its products include the Tixr fan-facing ticketing experience, Studio for back-office event management, Door for onsite scanning and entry, and reserved seating. Tixr says its platform offers open APIs and webhooks so organizers can pull real-time event and fan data into CRMs, analytics tools and custom integrations. Its developer hub at docs.tixr.com is password-protected.
image: https://cdn.prod.website-files.com/63770a30d8567453a8262011/6949b1fe556ea4d3f780cd6e_Open%20Graph%20Image%20-%20Home.webp
layout: provider
modified: '2026-12-25'
name: Tixr
nav: Providers
network: true
overview: 'Tixr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ticketing, Live Events, Event Management, and Music.


  Tixr''s developer surface includes engineering blog, support, and 16 more developer resources.'
plans:
- name: Tixr Plans Pricing
  plan_count: 0
  slug: tixr-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Tixr Rate Limits
  slug: tixr-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 14.3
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
  name: Tixr Domain Security
  slug: tixr-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tixr
tags:
- Company
- Ticketing
- Live Events
- Event Management
- Music
- Sports
- Webhook
website: https://www.tixr.com
---
