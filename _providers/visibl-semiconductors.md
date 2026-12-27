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
    mcp_server: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.visiblsemi.com/blog
- group: auth
  href: https://artifacts.apis.io/visibl-semiconductors/security/visibl-semiconductors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visibl-semiconductors-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.visiblsemi.com
- group: operate
  title: ''
  type: Contact
  url: https://www.visiblsemi.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.visiblsemi.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.visiblsemi.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/visiblsemi
- group: other
  title: ''
  type: X
  url: https://x.com/visiblsemi
- group: commercial
  href: https://artifacts.apis.io/visibl-semiconductors/terms/visibl-semiconductors-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/visibl-semiconductors-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/visibl-semiconductors/privacy/visibl-semiconductors-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/visibl-semiconductors-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/visibl-semiconductors/eligibility/visibl-semiconductors-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/visibl-semiconductors-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/visibl-semiconductors/ai-preferences/visibl-semiconductors-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/visibl-semiconductors-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/visibl-semiconductors/data-license/visibl-semiconductors-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/visibl-semiconductors-data-license.yml
created: '2026-07-17'
description: Visibl Semiconductors builds an AI-enabled coordination layer for custom chip design teams, positioning itself as "the first coordination layer for chip design." Its platform continuously monitors specifications against implementation to detect drift early, investigates issues by assembling evidence bundles, and proposes fixes through AI agents that require human approval before any change is deployed. The company frames this as a faster path to custom silicon and is backed by Y Combinator. As of this enrichment pass the company publishes a marketing website only and exposes no public API, developer portal, SDKs, or machine-readable API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/visibl-semiconductors.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.visiblsemi.com over HTTP.
  name: Visibl Semiconductors MCP Server
  slug: visibl-semiconductors
modified: '2026-10-06'
name: Visibl Semiconductors
nav: Providers
network: true
overview: 'Visibl Semiconductors is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Chip Design, Artificial Intelligence, and Electronic Design Automation.


  Visibl Semiconductors'' developer surface includes engineering blog and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.91
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/visibl-semiconductors/visibl-semiconductors-2026-09-02T170030.png
security:
- kind: domain-security
  name: Visibl Semiconductors Domain Security
  slug: visibl-semiconductors-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: visibl-semiconductors
tags:
- Company
- Semiconductors
- Chip Design
- Artificial Intelligence
- Electronic Design Automation
- Custom Silicon
- AI Agents
website: https://www.visiblsemi.com
---
