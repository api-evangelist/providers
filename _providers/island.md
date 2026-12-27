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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.island.io/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.island.io/
- group: company
  title: ''
  type: Blog
  url: https://www.island.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.island.io/product-support
- group: start
  title: ''
  type: Login
  url: https://management.island.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.island.io/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.island.io/legal/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.island.io/
- group: other
  title: ''
  type: Download
  url: https://download.island.io/
- group: auth
  href: https://artifacts.apis.io/island/security/island-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/island-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/island/terms/island-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/island-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/island/privacy/island-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/island-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/island/compliance/island-compliance.yml
  title: ''
  type: Attestations
  url: compliance/island-compliance.yml
- group: other
  href: https://artifacts.apis.io/island/eligibility/island-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/island-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/island/ai-preferences/island-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/island-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/island/data-license/island-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/island-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.island.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://island.io/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Island is the developer of the Enterprise Browser, a Chromium-based browser purpose-built for the enterprise that embeds security, data protection, and governance directly into the last mile of work. The platform unifies an Enterprise Browser, Enterprise AI, and an Enterprise Network (SASE) so organizations can control how users interact with SaaS and internal applications, enforcing data-loss prevention, privileged access, insider-risk controls, and zero-trust policy at the browser layer, and replacing VDI/DaaS for many contractor and BYOD scenarios. Island is a private cybersecurity company backed by Insight Partners and other investors. No public developer API or OpenAPI surface is published; administration is via the management console at management.island.io.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/island.png
layout: provider
modified: '2026-10-06'
name: Island
nav: Providers
network: true
overview: 'Island is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Enterprise Browser, Zero Trust, and SASE.


  Island''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 18.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.33
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/island/island-2026-07-25T222942.png
security:
- kind: domain-security
  name: Island Domain Security
  slug: island-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Island Trust Center
  slug: island-trust-center
  summary_line: trust center published
slug: island
tags:
- Company
- Cybersecurity
- Enterprise Browser
- Zero Trust
- SASE
- Data Protection
- Privileged Access Management
- Insider Risk
- Web Security
- AI Security
website: https://www.island.io/
---
