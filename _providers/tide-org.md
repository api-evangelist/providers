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
- group: agent
  href: https://artifacts.apis.io/tide-org/llms/tide-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tide-org-llms.txt
- group: other
  href: https://artifacts.apis.io/tide-org/hosts/tide-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tide-org-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.tide.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tide.org/Languages/NextJS/tidecloak-nextjs-tutorial-quickstart
- group: auth
  href: https://artifacts.apis.io/tide-org/security/tide-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tide-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tide.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tide.org/
- group: company
  title: ''
  type: Blog
  url: https://tide.org/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://tide.org/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tide.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tide.org/legal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tide-foundation
created: '2026-11-26'
description: Tide Foundation is a deep‑tech cybersecurity company focused on provable security and zero‑knowledge cryptography. Their mission is to make data breaches inconsequential by providing tools like TideCloak, an IAM server that splits cryptographic authority so no single party can access keys or forge tokens. The platform integrates with AI agents and offers SDKs for multiple languages, enabling developers to build secure applications quickly.
image: https://tide.org/og-image.jpg
layout: provider
modified: '2026-11-26'
name: Tide
nav: Providers
network: true
overview: 'Tide is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Zero Knowledge, Identity and Access Management, AI Integration, and SDK.


  Tide''s developer surface includes support, getting-started guide, documentation, engineering blog, pricing, and 7 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tide Domain Security
  slug: tide-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tide-org
tags:
- Cybersecurity
- Zero Knowledge
- Identity and Access Management
- AI Integration
- SDK
website: https://tide.org/
---
