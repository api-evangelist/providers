---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for creating and managing CloudShell environments — browser-based terminal sessions for AWS resource management.
  name: Amazon CloudShell API
  slug: amazon-cloudshell-api
artifact_total: 20
common:
- group: operate
  href: https://artifacts.apis.io/amazon-cloudshell/rate-limits/amazon-cloudshell-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-cloudshell-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudshell/plans/amazon-cloudshell-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-cloudshell-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudshell/rules/amazon-cloudshell-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudshell-spectral-rules.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/cloudshell/latest/userguide/cloudshell-AL2023-migration.md
- group: other
  href: https://artifacts.apis.io/amazon-cloudshell/hosts/amazon-cloudshell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-cloudshell-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudshell/vendors/amazon-cloudshell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-cloudshell-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/cloudshell/latest/userguide/getting-started.html
- group: auth
  href: https://artifacts.apis.io/amazon-cloudshell/security/amazon-cloudshell-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-cloudshell-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudshell/security/amazon-cloudshell-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-cloudshell-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudshell/security/amazon-cloudshell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-cloudshell-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/cloudshell/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/cloudshell/latest/userguide/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/developer/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/cloudshell/
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/aws-cloudshell
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-cloudshell/rules/amazon-cloudshell-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-cloudshell-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudshell/vocabulary/amazon-cloudshell-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloudshell-vocabulary.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudshell/llms/amazon-cloudshell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-cloudshell-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-cloudshell/well-known/amazon-cloudshell-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-cloudshell-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-cloudshell/well-known/amazon-cloudshell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-cloudshell-well-known.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudshell/mcp/amazon-cloudshell-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-cloudshell-mcp.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudshell/conformance/amazon-cloudshell-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-cloudshell-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudshell/lifecycle/amazon-cloudshell-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-cloudshell-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudshell/terms/amazon-cloudshell-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-cloudshell-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudshell/compliance/amazon-cloudshell-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-cloudshell-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudshell/eligibility/amazon-cloudshell-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-cloudshell-eligibility.yml
coverage:
  checked: '2026-11-11'
  detail: AWS CloudShell is a console-only terminal with no public API contract -- AWS publishes no Smithy model for it in aws/api-models-aws, no SDK client, and its CLI reference page 404s, while the control-plane host denies anonymous calls.
  evidence:
  - status: 403
    url: https://api.amazon.com/mcp
  - status: 403
    url: https://cloudshell.us-east-1.amazonaws.com/mcp
  - status: 403
    url: https://docs.aws.amazon.com/mcp
  - status: 200
    url: https://aws.amazon.com/cloudshell/
  - status: 403
    url: https://cloudshell.us-east-1.amazonaws.com/
  - status: 404
    url: https://docs.aws.amazon.com/cli/latest/reference/cloudshell/
  - status: 200
    url: https://docs.aws.amazon.com/cloudshell/latest/userguide/limits.html
  reason: no-developer-program
  state: none
created: '2026-03-16'
description: AWS CloudShell is a browser-based terminal that enables users to manage and explore AWS resources directly from the AWS Management Console. Pre-authenticated, pre-installed with AWS CLI and dev tools, with 1 GB of persistent storage per region.
features:
- description: Sign in with AWS Console credentials — no additional authentication required.
  name: Pre-Authenticated Access
- description: Amazon Linux 2 environment with AWS CLI, SDKs, and development tools pre-installed.
  name: Pre-Installed Tools
- description: Up to 1 GB of persistent storage per AWS region for scripts and configurations.
  name: Persistent Storage
- description: Running commands in CloudShell incurs no extra charges beyond standard AWS service fees.
  name: No Additional Cost
- description: Upload and download files directly from the browser.
  name: File Management
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-cloudshell.png
integrations:
- description: Launch directly from any AWS Console page with existing credentials.
  name: AWS Management Console
- description: Pre-installed and pre-configured AWS CLI for all service access.
  name: AWS CLI
- description: CloudShell inherits permissions from the signed-in IAM user or role.
  name: AWS IAM
- description: Upload files to and download files from S3 using CloudShell.
  name: Amazon S3
layout: provider
modified: '2026-11-11'
name: Amazon CloudShell
nav: Providers
network: true
overview: 'Amazon CloudShell is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Amazon Web Services, Cloud Shell, Terminal, CLI, and Browser-Based.


  The Amazon CloudShell catalog on APIs.io includes 1 Spectral governance ruleset.


  Amazon CloudShell''s developer surface includes getting-started guide, developer portal, documentation, support, engineering blog, developer console, signup flow, and 31 more developer resources.'
plans:
- name: Amazon CloudShell Plans Pricing
  plan_count: 1
  slug: amazon-cloudshell-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Amazon CloudShell Rate Limits
  slug: amazon-cloudshell-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 19
  extends: []
  name: Amazon CloudShell API Rules
  rule_count: 19
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 6
  slug: amazon-cloudshell-spectral-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 43.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.61
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.8
    catalog_earned_first_party: 20.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 28.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 64.3
  previous_composite: 45.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amazon-cloudshell/amazon-cloudshell-2026-07-25T195948.png
security:
- kind: domain-security
  name: Amazon CloudShell Domain Security
  slug: amazon-cloudshell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon CloudShell Vulnerability Disclosure
  slug: amazon-cloudshell-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon CloudShell Trust Center
  slug: amazon-cloudshell-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-cloudshell
tags:
- Amazon Web Services
- Cloud Shell
- Terminal
- CLI
- Browser-Based
use_cases:
- description: Execute AWS CLI commands from any browser without local setup.
  name: Quick CLI Access
- description: Run existing scripts with integrated AWS CLI documentation and auto-completion.
  name: Script Execution
- description: Reduce incident response times with seamless console-authenticated terminal access.
  name: Security Operations
- description: Provide consistent, pre-configured AWS environments for training and demonstrations.
  name: Training and Demos
website: https://aws.amazon.com/cloudshell/
---
