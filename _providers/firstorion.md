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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference discovered via developer portal (if any)
  name: First Orion API
  slug: first-orion-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/firstorion/plans/firstorion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firstorion-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/firstorion/conformance/firstorion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firstorion-conformance.yml
- group: agent
  href: https://artifacts.apis.io/firstorion/well-known/firstorion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firstorion-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firstorion.com/legal/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.firstorion.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firstorion.com/legal/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://firstorion.com/get-started/?target=enterprise-form
- group: company
  title: ''
  type: Blog
  url: https://firstorion.com/blog/spam-vs-scam
- group: docs
  title: ''
  type: APIReference
  url: https://developer.firstorion.com/firstorion-public/reference/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.firstorion.com/
- group: agent
  href: https://artifacts.apis.io/firstorion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/firstorion/llms/firstorion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firstorion-llms.txt
- group: other
  href: https://artifacts.apis.io/firstorion/hosts/firstorion-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/firstorion-hosts.yml
- group: other
  href: https://artifacts.apis.io/firstorion/vendors/firstorion-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/firstorion-vendors.yml
- group: auth
  href: https://artifacts.apis.io/firstorion/security/firstorion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firstorion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firstorion.com
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI or other machine-readable contract found on the provider's site.
  evidence:
  - status: 404
    url: https://api.firstorion.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: First Orion provides branded calling and messaging solutions that enable businesses to display their brand name, logo, and call reason on outbound calls, improving trust and answer rates. Their platform also offers secure RCS messaging with rich media, two‑way interactions, and STIR/SHAKEN authentication to protect against spam and fraud. Serving enterprises of all sizes, First Orion helps increase customer engagement, verify identity, and comply with industry standards such as ISO/IEC 27001:2022.
image: https://cdn.prod.website-files.com/68c9c6b00c8ad4ad4c2615fd/69d65b22d63e98ba1aef5dc5_First-Orion-Web-Search-Thumbnail-Gradient.png
layout: provider
modified: '2026-12-02'
name: Firstorion
nav: Providers
network: true
overview: 'Firstorion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Communications, Telephony, Messaging, and Security.


  Firstorion''s developer surface includes getting-started guide, engineering blog, API reference, documentation, and 12 more developer resources.'
plans:
- name: Firstorion Plans Pricing
  plan_count: 6
  slug: firstorion-plans-pricing
random_paper: 23
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 26.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 27.2
  provenance:
    conformance: first-party
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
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
security:
- kind: domain-security
  name: Firstorion Domain Security
  slug: firstorion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: firstorion
tags:
- Company
- Communications
- Telephony
- Messaging
- Security
website: https://firstorion.com
---
