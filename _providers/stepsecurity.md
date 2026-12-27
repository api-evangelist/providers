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
  band: agent-ready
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for StepSecurity platform covering Dev Machine Guard, Code Repo Security, Secure Registry, CI/CD Security, and Threat Intel.
  name: StepSecurity API
  slug: stepsecurity-api-2
- description: StepSecurity API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: StepSecurity API
  slug: stepsecurity-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/stepsecurity/plans/stepsecurity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stepsecurity-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stepsecurity/rules/stepsecurity-rules.yml
  title: ''
  type: Spectral
  url: rules/stepsecurity-rules.yml
- group: design
  href: https://artifacts.apis.io/stepsecurity/json-ld/stepsecurity-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stepsecurity-context.jsonld
- group: design
  href: https://artifacts.apis.io/stepsecurity/vocabulary/stepsecurity-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stepsecurity-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stepsecurity/data-model/stepsecurity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stepsecurity-data-model.yml
- group: operate
  href: https://artifacts.apis.io/stepsecurity/changelog/stepsecurity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stepsecurity-changelog.yml
- group: design
  href: https://artifacts.apis.io/stepsecurity/conformance/stepsecurity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stepsecurity-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stepsecurity/llms/stepsecurity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stepsecurity-llms.txt
- group: auth
  href: https://artifacts.apis.io/stepsecurity/well-known/stepsecurity-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stepsecurity-support-security.txt
- group: auth
  href: https://artifacts.apis.io/stepsecurity/well-known/stepsecurity-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stepsecurity-app-security.txt
- group: agent
  href: https://artifacts.apis.io/stepsecurity/well-known/stepsecurity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stepsecurity-well-known.yml
- group: other
  href: https://artifacts.apis.io/stepsecurity/hosts/stepsecurity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stepsecurity-hosts.yml
- group: other
  href: https://artifacts.apis.io/stepsecurity/vendors/stepsecurity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stepsecurity-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.stepsecurity.io/terms
- group: operate
  title: ''
  type: Support
  url: https://support.stepsecurity.io/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.stepsecurity.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stepsecurity.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.stepsecurity.io/newsroom
- group: start
  title: ''
  type: Login
  url: https://app.stepsecurity.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/step-security
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.stepsecurity.io/resources/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.stepsecurity.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stepsecurity.io/workspace/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stepsecurity.io/
- group: auth
  href: https://artifacts.apis.io/stepsecurity/security/stepsecurity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stepsecurity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stepsecurity.io
coverage:
  checked: '2026-12-18'
  detail: Documentation is provided as GitBook markdown without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.stepsecurity.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: StepSecurity provides a comprehensive platform to detect, prevent, and respond to software supply chain attacks. Their solution offers end‑to‑end protection for AI agents, developer workstations, open‑source packages, and CI/CD pipelines, integrating real‑time monitoring, vulnerability scanning, and automated remediation. By leveraging threat intelligence and behavior analytics, StepSecurity helps organizations secure their software delivery lifecycle against malicious code injection, dependency confusion, and other supply‑chain threats, ensuring compliance and reducing risk across the development ecosystem.
image: https://cdn.prod.website-files.com/673b71f0790aabf30bd30bc5/675201feb21f40cf2d9a0008_OpenGraph%20Image.png
json_schemas:
- name: GetAdministrationAdminConsoleResourcesGithubCloudOrganizatio
  property_count: 1
  slug: stepsecurity-get-administration-admin-console-resources-github-cloud-organizatio
- name: GetDeveloperMachinesMaliciousFilesRulesMdResponse
  property_count: 1
  slug: stepsecurity-get-developer-machines-malicious-files-rules-md-response
- name: GetWorkspaceGettingStartedQuickstartEnterpriseTierMdResponse
  property_count: 3
  slug: stepsecurity-get-workspace-getting-started-quickstart-enterprise-tier-md-response
jsonld:
- class_count: 3
  name: Stepsecurity Context
  property_count: 4
  slug: stepsecurity-context
layout: provider
modified: '2026-12-18'
name: StepSecurity
nav: Providers
network: true
overview: 'StepSecurity is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Software Supply Chain, DevOps, and API Protection.


  The StepSecurity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StepSecurity''s developer surface includes changelog, support, pricing, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: StepSecurity Plans Pricing
  plan_count: 6
  slug: stepsecurity-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: StepSecurity API Rules
  rule_count: 35
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 4
  slug: stepsecurity-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 37.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.28
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.1
    developer_ergonomics: 27.9
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StepSecurity Domain Security
  slug: stepsecurity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stepsecurity
tags:
- Company
- Security
- Software Supply Chain
- DevOps
- API Protection
website: https://www.stepsecurity.io
---
