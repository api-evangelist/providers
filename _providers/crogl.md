---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/crogl/plans/crogl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crogl-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://crogl.com
- group: commercial
  title: ''
  type: Pricing
  url: https://crogl.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://crogl.com/resources/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://crogl.com/resources/guides
- group: company
  title: ''
  type: Blog
  url: https://crogl.com/resources/blog
- group: operate
  title: Release Notes
  type: ChangeLog
  url: https://crogl.com/release-notes
- group: operate
  href: https://artifacts.apis.io/crogl/changelog/crogl-changelog.yml
  title: Changelog (artifact)
  type: ChangeLog
  url: changelog/crogl-changelog.yml
- group: operate
  title: Community
  type: Support
  url: https://crogl.com/community
- group: operate
  title: Contact
  type: Support
  url: https://crogl.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crogl.com/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://crogl.com/cookies
- group: company
  title: ''
  type: Careers
  url: https://crogl.com/careers
- group: other
  title: ''
  type: Events
  url: https://crogl.com/events
- group: other
  title: ''
  type: Download
  url: https://crogl.com/download
- group: auth
  href: https://artifacts.apis.io/crogl/security/crogl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crogl-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/crogl/llms/crogl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crogl-llms.txt
- group: other
  href: https://artifacts.apis.io/crogl/privacy/crogl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crogl-privacy-policy.yml
created: '2026-07-17'
description: Crogl is an enterprise AI security operations platform that deploys autonomous AI agents to investigate security alerts and threat advisories entirely within a customer's own infrastructure. Using a neurosymbolic approach that combines knowledge graphs, large language models, and security best practices, Crogl gathers context, queries existing security tools, and cross-references data across SIEM, EDR, ticketing, and data-lake systems without exfiltrating data. It is tool-agnostic — integrating with Splunk, Microsoft Sentinel, CrowdStrike, ServiceNow, Jira, Databricks, Snowflake, Amazon S3, and Cribl — and every action is auditable so human analysts retain final decisions. Crogl is offered as a free single-user deployment and an enterprise plan with SSO, RBAC, and 24/7 SLAs. It is a Menlo Ventures portfolio company. Crogl does not currently publish a public REST API, OpenAPI specification, or developer SDK; its API surface (connectors) is part of the on-premises product.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crogl.png
layout: provider
modified: '2026-07-18'
name: Crogl
nav: Providers
network: true
overview: 'Crogl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Security Operations, and SecOps.


  Crogl''s developer surface includes pricing, documentation, getting-started guide, engineering blog, changelog, support, and 12 more developer resources.'
plans:
- name: Crogl Plans Pricing
  plan_count: 2
  slug: crogl-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 20.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 19.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crogl/crogl-2026-07-25T210740.png
security:
- kind: domain-security
  name: Crogl Domain Security
  slug: crogl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: crogl
tags:
- Company
- Security
- Cybersecurity
- Security Operations
- SecOps
- Artificial Intelligence
- AI Agents
- Threat Detection
- SIEM
- On-Premises
website: https://crogl.com
---
