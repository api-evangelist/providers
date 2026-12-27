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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 11.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.studocu.com/blog/en/feed
- group: company
  title: ''
  type: Website
  url: https://www.studocu.com/
- group: company
  title: ''
  type: Blog
  url: https://www.studocu.com/blog/en/
- group: operate
  title: ''
  type: Support
  url: mailto:support@studocu.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.studocu.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.studocu.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.studocu.com/privacy
- group: agent
  href: https://artifacts.apis.io/studocu/well-known/studocu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/studocu-well-known.yml
- group: auth
  href: https://artifacts.apis.io/studocu/well-known/studocu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/studocu-security.txt
- group: auth
  title: ''
  type: Security
  url: https://studocu.com/vdp.html
- group: auth
  href: https://artifacts.apis.io/studocu/security/studocu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/studocu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/studocu/security/studocu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/studocu-domain-security.yml
created: '2026-07-17'
description: Studocu (operated by StudeerSnel B.V., Amsterdam) is a global online learning platform and study-materials marketplace where students access, share, and upload course documents, lecture notes, summaries, and exam prep across thousands of institutions and subjects. The platform layers AI study tools on top of its crowdsourced document library — an Ask AI chat, AI Notes generation, and an AI Quiz Generator — alongside course organization, study lists, and a Premium subscription for unlimited downloads and full document access. Backed by Partech and Point Nine, Studocu was added to the API Evangelist network as a portfolio company. It exposes no public developer API; this profile captures its public security, trust, and web-property surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/studocu.png
layout: provider
mcp_servers:
- description: Remote MCP server at agent-os-mcp.alpha.studocu.com over HTTP; 18 tools listed.
  name: Studocu MCP Server
  slug: studocu
modified: '2026-10-06'
name: Studocu
nav: Providers
network: true
overview: 'Studocu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Education, EdTech, and Study Materials.


  Studocu''s developer surface includes engineering blog, support, pricing, and 9 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 18.4
      score: 20.3
      weight: 0.15
    base: 12.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.19
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 9.5
  previous_composite: 13.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/studocu/studocu-2026-10-11T192926.png
security:
- kind: domain-security
  name: Studocu Domain Security
  slug: studocu-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Studocu Vulnerability Disclosure
  slug: studocu-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: studocu
tags:
- Company
- Marketplace
- Education
- EdTech
- Study Materials
- Document Sharing
- Learning
- Artificial Intelligence
website: https://www.studocu.com/
---
