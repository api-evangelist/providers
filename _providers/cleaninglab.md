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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://raw.githubusercontent.com
  baseurl_source: declared
  description: The Databricks Industry Solutions API from Cleaninglab — 1 operation(s) for databricks industry solutions.
  name: Cleaninglab Databricks Industry Solutions API
  slug: cleaninglab-databricks-industry-solutions-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/cleaninglab/rules/cleaninglab-rules.yml
  title: ''
  type: Spectral
  url: rules/cleaninglab-rules.yml
- group: build
  href: https://artifacts.apis.io/cleaninglab/cli/cleaninglab-cli.yml
  title: ''
  type: CLI
  url: cli/cleaninglab-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cleanlab.ai/trust/
- group: design
  href: https://artifacts.apis.io/cleaninglab/conformance/cleaninglab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cleaninglab-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cleaninglab/llms/cleaninglab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleaninglab-llms.txt
- group: auth
  href: https://artifacts.apis.io/cleaninglab/well-known/cleaninglab-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cleaninglab-security.txt
- group: agent
  href: https://artifacts.apis.io/cleaninglab/well-known/cleaninglab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleaninglab-well-known.yml
- group: other
  href: https://artifacts.apis.io/cleaninglab/hosts/cleaninglab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleaninglab-hosts.yml
- group: other
  href: https://artifacts.apis.io/cleaninglab/vendors/cleaninglab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleaninglab-vendors.yml
- group: build
  href: https://artifacts.apis.io/cleaninglab/packages/cleaninglab-packages.yml
  title: ''
  type: SDKs
  url: packages/cleaninglab-packages.yml
- group: build
  href: https://artifacts.apis.io/cleaninglab/packages/cleaninglab-packages.yml
  title: ''
  type: Packages
  url: packages/cleaninglab-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cleanlab.ai/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.cleanlab.ai/
- group: auth
  title: ''
  type: Security
  url: https://cleanlab.ai/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleanlab.ai/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://cleanlab.ai/news/
- group: other
  title: ''
  type: Leadership
  url: https://cleanlab.ai/team/
- group: company
  title: ''
  type: Blog
  url: https://cleanlab.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.cleanlab.ai/studio/quickstart/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cleanlab.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cleanlab
- group: auth
  href: https://artifacts.apis.io/cleaninglab/security/cleaninglab-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cleaninglab-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cleaninglab/security/cleaninglab-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cleaninglab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cleaninglab/security/cleaninglab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleaninglab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleanlab.ai
- group: commercial
  href: https://artifacts.apis.io/cleaninglab/terms/cleaninglab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleaninglab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleaninglab/privacy/cleaninglab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleaninglab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleaninglab/compliance/cleaninglab-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cleaninglab-compliance.yml
- group: other
  href: https://artifacts.apis.io/cleaninglab/eligibility/cleaninglab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cleaninglab-eligibility.yml
coverage:
  checked: '2026-10-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 404
    url: https://cleanlab.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-08'
description: Cleanlab provides AI safety tools to detect and remediate hallucinations, retrieval errors, and policy violations in AI agents. The platform offers guardrails, monitoring, and automated evaluation for LLM outputs, helping enterprises deploy trustworthy AI. Acquired by Handshake AI, Cleanlab serves developers with APIs, SDKs, and a web UI for real‑time error correction and compliance.
image: https://cleanlab.ai/_next/static/media/social-share-card-homepage.71fc9f90.png
layout: provider
modified: '2026-10-08'
name: Cleaninglab
nav: Providers
network: true
overview: 'Cleaninglab is listed with 1 API on the [APIs.io](https://apis.io/) network: Databricks Industry Solutions API. Tagged areas include Company, Artificial Intelligence, Safety, Monitoring, and Hallucination.


  The Cleaninglab catalog on APIs.io includes 1 Spectral governance ruleset.


  Cleaninglab''s developer surface includes CLI, support, engineering blog, getting-started guide, documentation, and 24 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Cleaninglab API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: cleaninglab-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 42.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.31
  coverage:
    artifact_dirs: 19
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.3
    contract_governance: 18.2
    contract_quality: 13.1
    developer_ergonomics: 39.5
    discoverability: 87.5
    operational_transparency: 14.3
  previous_composite: 44.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cleaninglab/cleaninglab-2026-11-03T124440.png
security:
- kind: domain-security
  name: Cleaninglab Domain Security
  slug: cleaninglab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cleaninglab Vulnerability Disclosure
  slug: cleaninglab-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cleaninglab Trust Center
  slug: cleaninglab-trust-center
  summary_line: SOC 2
slug: cleaninglab
tags:
- Company
- Artificial Intelligence
- Safety
- Monitoring
- Hallucination
website: https://cleanlab.ai
---
