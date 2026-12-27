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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/edge/conformance/edge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/edge/llms/edge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edge-llms.txt
- group: other
  href: https://artifacts.apis.io/edge/a2a/edge-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/edge-a2a.yml
- group: agent
  href: https://artifacts.apis.io/edge/well-known/edge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edge-well-known.yml
- group: other
  href: https://artifacts.apis.io/edge/hosts/edge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edge-hosts.yml
- group: other
  href: https://artifacts.apis.io/edge/vendors/edge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edge-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.withedge.com/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mintlify
- group: start
  title: ''
  type: GettingStarted
  url: https://help.withedge.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://help.withedge.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.withedge.com/llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.withedge.com
- group: auth
  href: https://artifacts.apis.io/edge/security/edge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edge-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.withedge.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.withedge.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withedge.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withedge.com/policies
- group: operate
  title: ''
  type: Contact
  url: https://www.withedge.com/contact-us
created: '2026-12-15'
description: 'Edge (Edge Innovations, Inc) builds task-based AI tools for intellectual property professionals. Its Certus product performs AI trademark clearance, generating search strategies and prioritizing results against a global trademark database, and its Ingenia product helps draft patent claims and specifications, including figures and sequences. Edge is backed by Y Combinator. No public developer API is published: the help.withedge.com docs host currently serves only the unmodified Mintlify starter-kit template.'
image: https://www.withedge.com/og-image.png
layout: provider
modified: '2026-12-15'
name: Edge
nav: Providers
network: true
overview: 'Edge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Intellectual Property, Patents, and Trademarks.


  Edge''s developer surface includes support, getting-started guide, documentation, API reference, engineering blog, and 13 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 15.1
      score: 19.4
      weight: 0.15
    base: 17.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.47
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.9
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Edge Domain Security
  slug: edge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edge
tags:
- Company
- Artificial Intelligence
- Intellectual Property
- Patents
- Trademarks
- Legal Tech
website: https://www.withedge.com
---
