---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Launchable (CloudBees Smart Tests) service API that the Launchable CLI calls to record builds, create test sessions, upload test results, request predictive test subsets and split subsets for para
  name: Launchable API
  slug: launchable-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/launchable/security/launchable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchable-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/launchable/plans/launchable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launchable-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudbees.com/capabilities/cloudbees-smart-tests
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.launchableinc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.launchableinc.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.launchableinc.com/resources/cli-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.launchableinc.com/getting-started/
- group: docs
  title: ''
  type: ProductDocumentation
  url: https://docs.cloudbees.com/docs/cloudbees-smart-tests/latest/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/launchableinc
- group: company
  title: ''
  type: Blog
  url: https://www.cloudbees.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.cloudbees.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cloudbees.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.launchableinc.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.launchableinc.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudbees.com/legal/privacy-policy
- group: build
  href: https://artifacts.apis.io/launchable/packages/launchable-packages.yml
  title: ''
  type: Packages
  url: packages/launchable-packages.yml
- group: build
  href: https://artifacts.apis.io/launchable/cli/launchable-cli.yml
  title: ''
  type: CLI
  url: cli/launchable-cli.yml
- group: agent
  href: https://artifacts.apis.io/launchable/well-known/launchable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/launchable-well-known.yml
- group: auth
  href: https://artifacts.apis.io/launchable/well-known/launchable-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/launchable-security.txt
- group: agent
  href: https://artifacts.apis.io/launchable/llms/launchable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/launchable-llms.txt
- group: design
  href: https://artifacts.apis.io/launchable/conformance/launchable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/launchable-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.cloudbees.com/company/trust-center
- group: auth
  href: https://artifacts.apis.io/launchable/security/launchable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/launchable-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/launchable/security/launchable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/launchable/security/launchable-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/launchable-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cloudbees.com/legal/security-policy
- group: design
  href: https://artifacts.apis.io/launchable/lifecycle/launchable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/launchable-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.cloudbeesstatus.com/
- group: operate
  href: https://artifacts.apis.io/launchable/changelog/launchable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/launchable-changelog.yml
- group: design
  href: https://artifacts.apis.io/launchable/conventions/launchable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/launchable-conventions.yml
- group: auth
  href: https://artifacts.apis.io/launchable/authentication/launchable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/launchable-authentication.yml
- group: start
  href: https://artifacts.apis.io/launchable/sandbox/launchable-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/launchable-sandbox.yml
created: '2026-07-17'
description: 'Launchable is a software development intelligence platform for continuous integration that applies machine learning to CI and test data to speed up software delivery. Its flagship capability, Predictive Test Selection, records builds, test sessions and test results from a team''s CI pipeline and returns a prioritized subset of tests most likely to fail for a given change, letting teams run a fraction of a suite while retaining most of its failure-detection power. The platform also provides test suite parallelization, flaky/unhealthy test detection, trends and test reporting, and Slack and GitHub notifications. Access is CLI-mediated: the open-source Launchable CLI (now the CloudBees Smart Tests CLI) wraps the service REST API and integrates with more than twenty test runners and build tools across Java, Python, Ruby, Go, JavaScript, .NET and Perl. Launchable was founded by Jenkins creator Kohsuke Kawaguchi and is now part of CloudBees, where the product ships as CloudBees Smart
  Tests.'
finops:
- has_sources: true
  method: derived
  name: Launchable Finops
  primary_unit: ''
  service_category: ''
  slug: launchable-finops
  template: true
image: https://cdn.prod.website-files.com/695e1939655d6c0175b126da/69a531b363ec7c7abb4b8a30_OG-Smart-Tests.png
layout: provider
modified: '2026-07-19'
name: Launchable
nav: Providers
network: true
overview: 'Launchable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Continuous Integration, Testing, Test Automation, and Developer Tools.


  Launchable''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 25 more developer resources.'
plans:
- name: Launchable Plans Pricing
  plan_count: 1
  slug: launchable-plans-pricing
random_paper: 39
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 15.1
      score: 30.7
      weight: 0.15
    base: 39.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.62
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 41.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/launchable/launchable-2026-07-25T224613.png
security:
- kind: authentication
  name: Launchable Authentication
  slug: launchable-authentication
  summary_line: apiKey/openIdConnect · 2 schemes
- kind: domain-security
  name: Launchable Domain Security
  slug: launchable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Launchable Vulnerability Disclosure
  slug: launchable-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Launchable Trust Center
  slug: launchable-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001:2022, ISO/IEC 27017:2015, ISO/IEC 27018:2025, CSA STAR, NIST CSF 2.0, GDPR, CCPA
slug: launchable
tags:
- Company
- Continuous Integration
- Testing
- Test Automation
- Developer Tools
- DevOps
- Machine Learning
- Software Delivery
- Predictive Test Selection
- CI/CD
website: https://www.cloudbees.com/capabilities/cloudbees-smart-tests
---
