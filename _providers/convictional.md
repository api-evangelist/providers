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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/convictional/llms/convictional-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convictional-llms.txt
- group: build
  href: https://artifacts.apis.io/convictional/packages/convictional-packages.yml
  title: ''
  type: SDKs
  url: packages/convictional-packages.yml
- group: build
  href: https://artifacts.apis.io/convictional/packages/convictional-packages.yml
  title: ''
  type: Packages
  url: packages/convictional-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://convictional.com/support/shutdown-faq
- group: auth
  title: ''
  type: Security
  url: https://convictional.com/handbook/policies/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/convictional
- group: other
  href: https://artifacts.apis.io/convictional/hosts/convictional-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/convictional-hosts.yml
- group: other
  href: https://artifacts.apis.io/convictional/vendors/convictional-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/convictional-vendors.yml
- group: auth
  href: https://artifacts.apis.io/convictional/security/convictional-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convictional-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.convictional.com/
- group: docs
  title: ''
  type: Documentation
  url: https://convictional.com/handbook/
- group: company
  title: ''
  type: Blog
  url: https://convictional.com/posts/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://convictional.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://convictional.com/policies/terms-of-service
- group: docs
  title: ''
  type: Documentation
  url: https://convictional.com/handbook/
- group: company
  title: ''
  type: Blog
  url: https://convictional.com/posts/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://convictional.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://convictional.com/policies/terms-of-service
coverage:
  checked: '2026-10-10'
  detail: No OpenAPI or other machine-readable contract was found at the company's domain despite probing known locations.
  evidence:
  - status: 200
    url: https://convictional.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-10'
description: Convictional is a platform that helps organizations align goals and improve decision‑making using AI‑driven collaborative tools. It offers products such as collaborative email, goal‑alignment dashboards, and research resources, and publishes extensive essays, research papers, and handbooks on AI, decision‑making, and organizational health. The company focuses on enhancing human‑AI collaboration in the workplace, providing resources for teams to stay mission‑aligned as AI agents take on more work.
image: https://storage.googleapis.com/convictional-static-assets/OG-image.png
layout: provider
modified: '2026-10-10'
name: Convictional
nav: Providers
network: true
overview: 'Convictional is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Goal-Alignment, Organizational-Health, and Platform.


  Convictional''s developer surface includes support, documentation, engineering blog, and 15 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 12.1
      score: 13.2
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.62
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 15.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/convictional/convictional-2026-11-03T125240.png
security:
- kind: domain-security
  name: Convictional Domain Security
  slug: convictional-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: convictional
tags:
- Artificial Intelligence
- Collaboration
- Goal-Alignment
- Organizational-Health
- Platform
website: https://www.convictional.com/
---
