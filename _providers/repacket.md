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
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://repacket.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.repacket.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.repacket.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.repacket.com/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.repacket.com/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@repacket.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.repacket.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.repacket.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.repacket.com/policy/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.repacket.com/policy/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/repacket
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.repacket.com/changelog/overview
- group: operate
  href: https://artifacts.apis.io/repacket/changelog/repacket-changelog.yml
  title: Repacket changelog (structured)
  type: ChangeLog
  url: changelog/repacket-changelog.yml
- group: other
  href: https://artifacts.apis.io/repacket/grpc/repacket-config.proto
  title: Repacket config proto schema
  type: Protobuf
  url: grpc/repacket-config.proto
- group: agent
  href: https://artifacts.apis.io/repacket/llms/repacket-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/repacket-llms.txt
- group: auth
  href: https://artifacts.apis.io/repacket/security/repacket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repacket-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/repacket/well-known/repacket-well-known.yml
  title: well-known probe (none published)
  type: WellKnown
  url: well-known/repacket-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/repacket/terms/repacket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/repacket-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/repacket/privacy/repacket-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/repacket-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/repacket/eligibility/repacket-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/repacket-eligibility.yml
created: '2026-07-17'
description: Repacket is an AI-native Secure Web Gateway (SWG) that makes endpoint security simple by blocking the majority of online threats by default. It protects organizations from phishing, malware, and sensitive-data leaks while giving teams visibility and control over AI usage and file uploads. Repacket runs as a managed client on Windows and macOS (deployable via MDM such as Intune, Jamf, and Kandji) and enforces traffic policy through modules for content filtering, data loss prevention (DLP), firewall/category access control, app discovery, phishing and session protection, just-in-time exceptions, and audit logging. Policy is expressed through a Protocol Buffers configuration schema. Backed by Initialized Capital.
image: https://cdn.prod.website-files.com/6793e21cbf750f00f470df62/688a5c5d6c71954566bc66a1_image%20(5).png
layout: provider
modified: '2026-07-21'
name: Repacket
nav: Providers
network: true
overview: 'Repacket is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Saas, Security, Secure Web Gateway, and Data Loss Prevention.


  Repacket''s developer surface includes documentation, getting-started guide, engineering blog, support, pricing, signup flow, changelog, and 13 more developer resources.'
random_paper: 7
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 31.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 31.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/repacket/repacket-2026-09-02T153448.png
security:
- kind: domain-security
  name: Repacket Domain Security
  slug: repacket-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: repacket
tags:
- Company
- Enterprise Saas
- Security
- Secure Web Gateway
- Data Loss Prevention
- Phishing Prevention
- Endpoint Security
- Content Filtering
- Firewall
- Network Security
website: https://repacket.com
---
