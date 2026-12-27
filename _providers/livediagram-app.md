---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/livediagram-app/well-known/livediagram-app-livediagram-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/livediagram-app-livediagram-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.livediagram.app/help/policies/report-a-vulnerability/
- group: auth
  href: https://artifacts.apis.io/livediagram-app/well-known/livediagram-app-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/livediagram-app-www-security.txt
- group: auth
  href: https://artifacts.apis.io/livediagram-app/well-known/livediagram-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/livediagram-app-security.txt
- group: agent
  href: https://artifacts.apis.io/livediagram-app/well-known/livediagram-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livediagram-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/livediagram-app/hosts/livediagram-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livediagram-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/livediagram-app/vendors/livediagram-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livediagram-app-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.livediagram.app/help/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.livediagram.app/help/getting-started/sharing-your-document/
- group: auth
  href: https://artifacts.apis.io/livediagram-app/security/livediagram-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/livediagram-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/livediagram-app/security/livediagram-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livediagram-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livediagram.app/
coverage:
  detail: Provider docs are served as JavaScript‑rendered pages with no static OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.livediagram.app/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: LiveDiagram provides a real‑time collaborative canvas for diagrams, whiteboards, and workshops. Users can create and share a variety of templates such as flowcharts, mind maps, Gantt charts, and SWOT analyses without signing up. The platform integrates AI assistance, supports multiple workspaces, and offers free, open‑source usage for teams to plan, design, and present ideas together.
image: https://www.livediagram.app/opengraph-image?6fbe460c4a76c65f
layout: provider
modified: '2026-11-17'
name: LiveDiagram
nav: Providers
network: true
overview: 'LiveDiagram is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Diagramming, Collaboration, Whiteboard, Workshops, and Open Source.


  LiveDiagram''s developer surface includes support, getting-started guide, and 10 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 10.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.63
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/livediagram-app/livediagram-app-2026-12-08T224955.png
security:
- kind: domain-security
  name: LiveDiagram Domain Security
  slug: livediagram-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LiveDiagram Vulnerability Disclosure
  slug: livediagram-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: livediagram-app
tags:
- Diagramming
- Collaboration
- Whiteboard
- Workshops
- Open Source
- Real-Time Editing
- Templates
website: https://livediagram.app/
---
