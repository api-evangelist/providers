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
api_count: 1
apis:
- description: Provides access to the directory of launch platforms and backlink submission sites.
  name: Where To Submit API
  slug: where-to-submit-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/wheretosubmit-org/plans/wheretosubmit-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wheretosubmit-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/wheretosubmit-org/llms/wheretosubmit-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wheretosubmit-org-llms.txt
- group: other
  href: https://artifacts.apis.io/wheretosubmit-org/hosts/wheretosubmit-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wheretosubmit-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/wheretosubmit-org/vendors/wheretosubmit-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wheretosubmit-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wheretosubmit.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wheretosubmit.org/privacy
- group: start
  title: ''
  type: Login
  url: https://wheretosubmit.org/login
- group: auth
  href: https://artifacts.apis.io/wheretosubmit-org/security/wheretosubmit-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wheretosubmit-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wheretosubmit.org
- group: docs
  title: ''
  type: Documentation
  url: https://wheretosubmit.org/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://wheretosubmit.org/pricing
- group: company
  title: ''
  type: About
  url: https://wheretosubmit.org/about
coverage:
  checked: '2026-12-20'
  detail: Developer portal page lists API features but provides no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://wheretosubmit.org/c/dev
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Where To Submit is an Indie Hacker curated directory offering a searchable list of launch platforms and backlink submission sites. It provides pricing, domain authority metrics, traffic estimates, and step‑by‑step guides to help makers submit their products and track approvals. The site also hosts an MCP server for agent skill integration and offers tools like a Chrome extension.
image: https://wheretosubmit.org/opengraph-image.png
layout: provider
modified: '2026-12-19'
name: Where To Submit
nav: Providers
network: true
overview: 'Where To Submit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Directory, Indie-Hacker, Backlink, Launch-Platforms, and Tools.


  Where To Submit''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: Where To Submit Plans Pricing
  plan_count: 3
  slug: wheretosubmit-org-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 20.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Where To Submit Domain Security
  slug: wheretosubmit-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wheretosubmit-org
tags:
- Directory
- Indie-Hacker
- Backlink
- Launch-Platforms
- Tools
website: https://wheretosubmit.org
---
