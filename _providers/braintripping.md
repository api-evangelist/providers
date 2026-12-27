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
- group: auth
  href: https://artifacts.apis.io/braintripping/well-known/braintripping-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/braintripping-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/braintripping/well-known/braintripping-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/braintripping-well-known.yml
- group: other
  href: https://artifacts.apis.io/braintripping/hosts/braintripping-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/braintripping-hosts.yml
- group: build
  href: https://artifacts.apis.io/braintripping/integrations/braintripping-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/braintripping-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/braintripping/vendors/braintripping-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/braintripping-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.braintripping.com/
- group: auth
  href: https://artifacts.apis.io/braintripping/security/braintripping-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/braintripping-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.braintripping.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/braintripping
coverage:
  checked: '2026-12-19'
  detail: Home page returns a JavaScript shell with no machine-readable documentation.
  evidence:
  - status: 200
    url: https://www.braintripping.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: BrainTripping is a whimsical Markov-chain language game founded by Matthew Huebert in the Y Combinator Summer 2012 batch. It lets players step inside the vocabularies of famous historical and modern figures and compose their own sentences, constrained to that person's word patterns. The company is no longer active as a startup; today the BrainTripping GitHub organization publishes open-source ClojureScript tooling such as cljs-live, magic-tree, and the Lark editor. The public surface is a single-page ClojureScript web app at braintripping.com and it exposes no public REST API, SDK, or developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/braintripping.png
layout: provider
modified: '2026-07-18'
name: BrainTripping
nav: Providers
network: true
overview: 'BrainTripping is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Language, Games, Natural Language Processing, and Clojure Script.


  BrainTripping''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 8.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.11
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 14.3
  previous_composite: 7.1
  provenance: null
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
screenshot: https://apis.io/screenshots/braintripping/braintripping-2026-07-25T203710.png
security:
- kind: domain-security
  name: BrainTripping Domain Security
  slug: braintripping-domain-security
  summary_line: TLSv1.3 · HSTS
slug: braintripping
tags:
- Company
- Language
- Games
- Natural Language Processing
- Clojure Script
- Open Source
- Y Combinator
website: https://www.braintripping.com/
---
