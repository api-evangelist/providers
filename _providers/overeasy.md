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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/overeasy/hosts/overeasy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/overeasy-hosts.yml
- group: other
  href: https://artifacts.apis.io/overeasy/vendors/overeasy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/overeasy-vendors.yml
- group: build
  href: https://artifacts.apis.io/overeasy/packages/overeasy-packages.yml
  title: ''
  type: SDKs
  url: packages/overeasy-packages.yml
- group: build
  href: https://artifacts.apis.io/overeasy/packages/overeasy-packages.yml
  title: ''
  type: Packages
  url: packages/overeasy-packages.yml
- group: auth
  href: https://artifacts.apis.io/overeasy/security/overeasy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overeasy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.overeasy.sh/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/overeasy-sh
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/overeasy-sh/overeasy
coverage:
  checked: '2026-12-23'
  detail: www.overeasy.sh is a waitlist-only single-page site for an unreleased consumer 'Productive Life OS' that answers every path with the same homepage, and the earlier docs host docs.overeasy.sh for its open-source vision library no longer resolves, so no web API, docs or contract is published.
  evidence:
  - status: 200
    url: https://www.overeasy.sh/
  - status: 0
    url: https://overeasy.sh/
  - status: 0
    url: https://docs.overeasy.sh/
  - status: 200
    url: https://www.overeasy.sh/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Overeasy (overeasy.sh) is a Y Combinator-backed company. Its site now presents a pre-launch consumer product, the 'Productive Life OS' (beta 2026, waitlist only), an AI assistant that reads a person's calendar, mail, messages, photos, health and bank data and proposes and makes schedule, relationship and finance moves. Earlier the company published Overeasy, an open-source MIT-licensed Python framework for orchestrating zero-shot computer vision agents (github.com/overeasy-sh, PyPI 'overeasy'), which has not been updated since August 2024. No public web API, developer program or API documentation is published.
layout: provider
modified: '2026-12-23'
name: Overeasy
nav: Providers
network: true
overview: Overeasy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Personal Productivity, Consumer, and Computer Vision.
random_paper: 38
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 6.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Overeasy Domain Security
  slug: overeasy-domain-security
  summary_line: no transport/DNS hardening detected
slug: overeasy
tags:
- Company
- Artificial Intelligence
- Personal Productivity
- Consumer
- Computer Vision
- Open Source
- Python
website: https://www.overeasy.sh/
---
