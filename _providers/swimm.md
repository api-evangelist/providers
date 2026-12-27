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
- group: company
  title: ''
  type: Website
  url: https://swimm.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.swimm.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.swimm.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.swimm.io/getting-started-guide/
- group: operate
  title: ''
  type: Support
  url: https://docs.swimm.io/support/
- group: company
  title: ''
  type: Blog
  url: https://swimm.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swimmio
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swimm.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swimm.io/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://swimm.io/legal/service-organization-control-soc-2
- group: auth
  href: https://artifacts.apis.io/swimm/security/swimm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swimm-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/swimm/terms/swimm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swimm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swimm/privacy/swimm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swimm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/swimm/compliance/swimm-compliance.yml
  title: ''
  type: Attestations
  url: compliance/swimm-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/swimm/data-license/swimm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/swimm-data-license.yml
created: '2026-07-17'
description: Swimm is a codebase-understanding and modernization platform that combines deterministic static analysis, AI agents, and senior engineers to help teams understand, document, and safely transform large or legacy codebases. Its core product is an AI coding assistant that helps developers understand complex code and capture that knowledge as code-coupled documentation that stays in sync with the source, with IDE integrations, CI verification, and an agentic context layer that feeds validated knowledge to tools like Copilot, Cursor, and Claude Code. Swimm also runs large-scale modernization engagements (.NET, Java, monolith-to-microservices, and mainframe/COBOL). Swimm publishes product documentation, a getting-started guide, IDE and CI integrations, and a GitHub organization, but does not expose a public REST/developer API, SDK packages, or OpenAPI specification at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swimm.png
layout: provider
modified: '2026-07-21'
name: Swimm
nav: Providers
network: true
overview: 'Swimm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DevOps, Documentation, Developer Tools, and Code Modernization.


  Swimm''s developer surface includes documentation, getting-started guide, support, engineering blog, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 21.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 21.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swimm/swimm-2026-09-02T161404.png
security:
- kind: domain-security
  name: Swimm Domain Security
  slug: swimm-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: swimm
tags:
- Company
- DevOps
- Documentation
- Developer Tools
- Code Modernization
- Artificial Intelligence
- Knowledge Management
- Legacy Modernization
website: https://swimm.io/
---
