---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
api_count: 1
apis:
- description: Periodix API provides endpoints for managing AI sales agents and related resources. Documentation is available at the Periodix website.
  name: Periodix API
  slug: periodix-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/periodix-net/hosts/periodix-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/periodix-net-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Periodix
- group: auth
  href: https://artifacts.apis.io/periodix-net/security/periodix-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/periodix-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://periodix.net/
- group: company
  title: ''
  type: Blog
  url: https://periodix.net/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://periodix.net/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://periodix.net/terms-of-service
coverage:
  checked: '2026-11-20'
  detail: Periodix site returns HTML for /openapi.json and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://periodix.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Periodix provides AI-powered sales agents that automate outreach, engage leads, handle objections, and book calls. Their platform offers unlimited outreach sequences, smart inbox management, and customizable re‑engagement for LinkedIn profiles, aiming to increase closed‑deal rates by up to five times. The service includes pricing tiers for individual or multiple profiles, a 14‑day money‑back guarantee, and integrates with Calendly for scheduling. Periodix positions itself as a scalable solution for high‑volume sales teams seeking AI‑driven conversation automation.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/2QepFlo74ygrbWOqEbGugZdCXyg1/social-images/social-1777999120925-Gemini_Generated_Image_y8yoyvy8yoyvy8yo.webp
layout: provider
modified: '2026-11-20'
name: Periodix
nav: Providers
network: true
overview: 'Periodix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales, Automation, Lead Generation, and Software-as-a-Service.


  Periodix''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 6.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Periodix Domain Security
  slug: periodix-net-domain-security
  summary_line: TLSv1.3 · DMARC
slug: periodix-net
tags:
- Artificial Intelligence
- Sales
- Automation
- Lead Generation
- Software-as-a-Service
website: https://periodix.net/
---
