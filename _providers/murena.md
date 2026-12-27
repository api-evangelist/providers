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
- group: other
  href: https://artifacts.apis.io/murena/hosts/murena-hosts.yml
  title: ''
  type: Hosts
  url: hosts/murena-hosts.yml
- group: auth
  href: https://artifacts.apis.io/murena/security/murena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/murena-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://murena.com/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.mdm.murena.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.mdm.murena.com/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://murena.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://murena.com/media/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://murena.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://murena.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://murena.com/faq/
- group: operate
  title: ''
  type: Contact
  url: https://murena.com/contact-us/
coverage:
  checked: '2026-11-24'
  detail: Murena sells /e/OS phones, a murena.io cloud workspace and an MDM service; its only documentation (doc.mdm.murena.com) is a click-through admin user guide with no API, and no OpenAPI, GraphQL, MCP, llms.txt or developer page exists on murena.com, api.murena.com or the docs host.
  evidence:
  - status: 200
    url: https://doc.mdm.murena.com/
  - status: 404
    url: https://murena.com/developers/
  - status: 404
    url: https://murena.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Murena is a French company selling privacy-focused, de-Googled smartphones and tablets running the /e/OS mobile operating system, together with Murena Workspace (an online cloud suite of email, storage, calendar and office tools at murena.io) and a Murena MDM device-management service for businesses. It publishes an MDM user guide but no public developer API or machine-readable contract.
image: https://murena.com/wp-content/uploads/2025/05/Logo-Black.png
layout: provider
modified: '2026-11-24'
name: Murena
nav: Providers
network: true
overview: 'Murena is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Privacy, Smartphones, Mobile Operating Systems, and Cloud Storage.


  Murena''s developer surface includes documentation, getting-started guide, engineering blog, support, and 7 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 13.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Murena Domain Security
  slug: murena-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: murena
tags:
- Company
- Privacy
- Smartphones
- Mobile Operating Systems
- Cloud Storage
- Mobile Device Management
website: https://murena.com/
---
