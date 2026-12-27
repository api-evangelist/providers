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
  href: https://artifacts.apis.io/anniecannons/hosts/anniecannons-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anniecannons-hosts.yml
- group: other
  href: https://artifacts.apis.io/anniecannons/vendors/anniecannons-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anniecannons-vendors.yml
- group: auth
  href: https://artifacts.apis.io/anniecannons/security/anniecannons-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anniecannons-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anniecannons.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anniecannons.org/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://anniecannons.org/get-involved/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anniecannons
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anniecannons/
coverage:
  checked: '2026-12-09'
  detail: anniecannons.com redirects to anniecannons.org, a React single-page site for a survivor coding-training nonprofit that answers its HTML shell for every path (/openapi.json, /llms.txt, /.well-known/*) and links no API, developer docs or developer portal; its GitHub org holds only student curriculum repos.
  evidence:
  - status: 200
    url: https://anniecannons.com
  - status: 200
    url: https://anniecannons.org/openapi.json
  - status: 200
    url: https://anniecannons.org/.well-known/agent-card.json
  - status: 200
    url: https://github.com/anniecannons
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: AnnieCannons, Inc. is a San Francisco nonprofit (EIN 47-3202155) that trains, prepares and connects people who have experienced human trafficking to sustainable careers in technology, through a project-based coding training program in full-stack and AI engineering, student-success support, career development and paid apprenticeships. It also builds ResourceFull, a platform matching people seeking help with service providers, developed by its students. It publishes no public API or developer program.
layout: provider
modified: '2026-12-09'
name: AnnieCannons
nav: Providers
network: true
overview: AnnieCannons is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Education, Coding Bootcamp, and Workforce Development.
random_paper: 35
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 18.4
      score: 4.8
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.74
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  previous_composite: 4.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AnnieCannons Domain Security
  slug: anniecannons-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anniecannons
tags:
- Company
- Non-Profit
- Education
- Coding Bootcamp
- Workforce Development
- Human Trafficking Survivors
- Social Impact
website: https://anniecannons.org/
---
