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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/labnotes-org/llms/labnotes-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/labnotes-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/labnotes-org/well-known/labnotes-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/labnotes-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/labnotes-org/hosts/labnotes-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/labnotes-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/labnotes-org/vendors/labnotes-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/labnotes-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/labnotes-org/security/labnotes-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/labnotes-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://labnotes.org/
coverage:
  checked: '2026-11-14'
  detail: OpenAPI spec endpoints on api.labnotes.org returned 403, indicating no public machine‑readable contract.
  evidence:
  - status: 403
    url: https://api.labnotes.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Labnotes is a personal tech newsletter and community platform run by Assaf Arkin. The site offers weekly newsletters covering software design, development, management, culture, and technology trends. It also hosts a collection of tools, plugins, and projects such as the Epical health record app, the Kedge Obsidian plugin, and the Rentail micro‑merchant platform. Visitors can subscribe via RSS, buy the author a coffee, and follow links to related social profiles and open‑source repositories.
image: https://labnotes.org/content/images/2019/12/powerpuff.png
layout: provider
modified: '2026-11-14'
name: Labnotes
nav: Providers
network: true
overview: Labnotes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Newsletters, Community, Tech, Software Design, and Personal Brand.
random_paper: 29
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 6.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 5.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Labnotes Domain Security
  slug: labnotes-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: labnotes-org
tags:
- Newsletters
- Community
- Tech
- Software Design
- Personal Brand
website: https://labnotes.org/
---
