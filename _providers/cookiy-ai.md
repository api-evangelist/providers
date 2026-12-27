---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Cookiy AI Agentic Access
  operation_count: 29
  slug: cookiy-ai-agentic-access
  summary_line: 29 operations · 11 acting
api_count: 2
apis:
- baseURL: https://s-api.cookiy.ai/api
  baseurl_source: declared
  description: The Quant Surveys API from Cookiy AI — 8 operation(s) for quant surveys.
  name: Cookiy AI Quant Surveys API
  slug: cookiy-ai-quant-surveys-api
- baseURL: https://s-api.cookiy.ai/api
  baseurl_source: declared
  description: The Studies API from Cookiy AI — 4 operation(s) for studies.
  name: Cookiy AI Studies API
  slug: cookiy-ai-studies-api
- baseURL: https://s-api.cookiy.ai/api
  baseurl_source: declared
  description: The Studies / Checkout API from Cookiy AI — 1 operation(s) for studies / checkout.
  name: Cookiy AI Studies / Checkout API
  slug: cookiy-ai-studies-checkout-api
- baseURL: https://s-api.cookiy.ai/api
  baseurl_source: declared
  description: The Studies / Discussion Guide API from Cookiy AI — 1 operation(s) for studies / discussion guide.
  name: Cookiy AI Studies / Discussion Guide API
  slug: cookiy-ai-studies-discussion-guide-api
- baseURL: https://s-api.cookiy.ai/api
  baseurl_source: declared
  description: The Studies / Interviews API from Cookiy AI — 3 operation(s) for studies / interviews.
  name: Cookiy AI Studies / Interviews API
  slug: cookiy-ai-studies-interviews-api
- baseURL: https://s-api.cookiy.ai/api
  baseurl_source: declared
  description: The Studies / Recruit API from Cookiy AI — 2 operation(s) for studies / recruit.
  name: Cookiy AI Studies / Recruit API
  slug: cookiy-ai-studies-recruit-api
- baseURL: https://s-api.cookiy.ai/api
  baseurl_source: declared
  description: The Studies / Report API from Cookiy AI — 3 operation(s) for studies / report.
  name: Cookiy AI Studies / Report API
  slug: cookiy-ai-studies-report-api
- baseURL: https://s-api.cookiy.ai/api
  baseurl_source: declared
  description: The Studies / Synthetic Interview API from Cookiy AI — 2 operation(s) for studies / synthetic interview.
  name: Cookiy AI Studies / Synthetic Interview API
  slug: cookiy-ai-studies-synthetic-interview-api
- baseURL: https://s-api.cookiy.ai/api
  baseurl_source: declared
  description: The User API from Cookiy AI — 1 operation(s) for user.
  name: Cookiy AI User API
  slug: cookiy-ai-user-api
artifact_total: 41
common:
- group: other
  href: https://artifacts.apis.io/cookiy-ai/capabilities/cookiy-ai-capability-edges.yml
  title: Cookiy AI Business Capability Map
  type: CapabilityMap
  url: capabilities/cookiy-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cookiy-ai/agentic-access/cookiy-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cookiy-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cookiy-ai/rules/cookiy-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/cookiy-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/cookiy-ai/json-ld/cookiy-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cookiy-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/cookiy-ai/vocabulary/cookiy-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cookiy-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cookiy-ai/data-model/cookiy-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cookiy-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/cookiy-ai/cli/cookiy-ai-cli.yml
  title: ''
  type: CLI
  url: cli/cookiy-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/cookiy-ai/conventions/cookiy-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cookiy-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/cookiy-ai/conventions/cookiy-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cookiy-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cookiy.ai/security/
- group: operate
  href: https://artifacts.apis.io/cookiy-ai/lifecycle/cookiy-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cookiy-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cookiy-ai/lifecycle/cookiy-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cookiy-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cookiy-ai/errors/cookiy-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cookiy-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cookiy-ai/conformance/cookiy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cookiy-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/cookiy-ai/overlays/cookiy-ai-security-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cookiy-ai-security-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cookiy-ai/well-known/cookiy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cookiy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cookiy-ai/hosts/cookiy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cookiy-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cookiy-ai/integrations/cookiy-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cookiy-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cookiy-ai/vendors/cookiy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cookiy-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/cookiy-ai/packages/cookiy-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/cookiy-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/cookiy-ai/packages/cookiy-ai-packages.yml
  title: ''
  type: Packages
  url: packages/cookiy-ai-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://cookiy.ai/pricing-research/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.cookiy.ai/
- group: auth
  href: https://artifacts.apis.io/cookiy-ai/authentication/cookiy-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cookiy-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cookiy-ai/security/cookiy-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cookiy-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cookiy-ai/security/cookiy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cookiy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cookiy.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cookiy-ai
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/cookiy-ai/user-research-skill
- group: start
  title: ''
  type: GettingStarted
  url: https://cookiy.ai/agent-skill/
- group: start
  title: ''
  type: Login
  url: https://s.cookiy.ai/console-login
- group: auth
  title: ''
  type: Security
  url: https://cookiy.ai/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cookiy.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cookiy.ai/privacy/
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://cookiy.ai/dpa/
- group: other
  title: ''
  type: SubProcessors
  url: https://cookiy.ai/subprocessors/
- group: company
  title: ''
  type: About
  url: https://cookiy.ai/about/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cookiy/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@CookiyAI
- group: commercial
  href: https://artifacts.apis.io/cookiy-ai/terms/cookiy-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cookiy-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cookiy-ai/privacy/cookiy-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cookiy-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cookiy-ai/compliance/cookiy-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cookiy-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/cookiy-ai/eligibility/cookiy-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cookiy-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cookiy-ai/data-license/cookiy-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cookiy-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cookiy-ai/sell-sessions-skill
created: '2026-11-04'
description: Cookiy AI (Cookiy, Inc.) is a San Francisco AI user research company. Its platform recruits real participants, from consumers to verified experts, runs AI-moderated interviews that teams can watch live with translation, fields quantitative surveys, and analyses themes, tone and emotion into reports. It also publishes an open-source, MIT-licensed User Research Skill and CLI (npx cookiy-ai) that let AI agents such as Claude Code, Codex and Cursor run interviews and surveys with real people. Sister businesses include Cookiy Labs (human data for AI labs) and Cookiy Earn (paid studies for participants).
image: https://cookiy.ai/og-image.png
json_schemas:
- name: V1DiscussionGuideResponseDto
  property_count: 3
  slug: cookiy-ai-v1-discussion-guide-response-dto
- name: V1FakeInterviewBodyDto
  property_count: 5
  slug: cookiy-ai-v1-fake-interview-body-dto
- name: V1FakeInterviewGenerateResponseDto
  property_count: 5
  slug: cookiy-ai-v1-fake-interview-generate-response-dto
- name: V1FakeInterviewPreviewResponseDto
  property_count: 6
  slug: cookiy-ai-v1-fake-interview-preview-response-dto
- name: V1InterviewListResponseDto
  property_count: 7
  slug: cookiy-ai-v1-interview-list-response-dto
- name: V1InterviewPlaybackListResponseDto
  property_count: 1
  slug: cookiy-ai-v1-interview-playback-list-response-dto
- name: V1InterviewTranscriptResponseDto
  property_count: 2
  slug: cookiy-ai-v1-interview-transcript-response-dto
- name: V1QuantSurveyCreateBodyDto
  property_count: 6
  slug: cookiy-ai-v1-quant-survey-create-body-dto
- name: V1QuantSurveyReportResponseDto
  property_count: 5
  slug: cookiy-ai-v1-quant-survey-report-response-dto
- name: V1RecruitCintBodyDto
  property_count: 8
  slug: cookiy-ai-v1-recruit-cint-body-dto
- name: V1RecruitConfirmResponseDto
  property_count: 7
  slug: cookiy-ai-v1-recruit-confirm-response-dto
- name: V1RecruitPreviewResponseDto
  property_count: 12
  slug: cookiy-ai-v1-recruit-preview-response-dto
- name: V1ReportContentResponseDto
  property_count: 6
  slug: cookiy-ai-v1-report-content-response-dto
- name: V1ReportGenerateBodyDto
  property_count: 3
  slug: cookiy-ai-v1-report-generate-body-dto
- name: V1ReportGenerateResponseDto
  property_count: 3
  slug: cookiy-ai-v1-report-generate-response-dto
- name: V1ReportShareLinkResponseDto
  property_count: 3
  slug: cookiy-ai-v1-report-share-link-response-dto
- name: V1StudyActivityResponseDto
  property_count: 7
  slug: cookiy-ai-v1-study-activity-response-dto
- name: V1StudyCheckoutResponseDto
  property_count: 5
  slug: cookiy-ai-v1-study-checkout-response-dto
- name: V1StudyCreateResponseDto
  property_count: 4
  slug: cookiy-ai-v1-study-create-response-dto
- name: V1UserInfoResponseDto
  property_count: 1
  slug: cookiy-ai-v1-user-info-response-dto
jsonld:
- class_count: 38
  name: Cookiy Ai Context
  property_count: 103
  slug: cookiy-ai-context
layout: provider
modified: '2026-11-04'
name: Cookiy AI
nav: Providers
network: true
overview: 'Cookiy AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Quant Surveys API, Studies API, Studies / Checkout API, and 6 more. Tagged areas include Company, User Research, AI Interviews, Surveys, and Market Research.


  The Cookiy AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cookiy AI''s developer surface includes CLI, pricing, documentation, authentication, getting-started guide, YouTube channel, and 39 more developer resources.'
plans:
- name: Cookiy AI Plans Pricing
  plan_count: 0
  slug: cookiy-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Cookiy AI Rate Limits
  slug: cookiy-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Cookiy AI API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 5
  slug: cookiy-ai-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.6
  coverage:
    artifact_dirs: 34
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 62.0
    developer_ergonomics: 50.6
    discoverability: 68.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cookiy AI Authentication
  slug: cookiy-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Cookiy AI Domain Security
  slug: cookiy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cookiy AI Trust Center
  slug: cookiy-ai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 4
skills:
- name: generate-and-share-a-study-report
  slug: cookiy-ai-generate-and-share-a-study-report
  url: https://artifacts.apis.io/cookiy-ai/skills/cookiy-ai-generate-and-share-a-study-report.md
- name: run-a-qualitative-interview-study
  slug: cookiy-ai-run-a-qualitative-interview-study
  url: https://artifacts.apis.io/cookiy-ai/skills/cookiy-ai-run-a-qualitative-interview-study.md
- name: run-a-quantitative-survey
  slug: cookiy-ai-run-a-quantitative-survey
  url: https://artifacts.apis.io/cookiy-ai/skills/cookiy-ai-run-a-quantitative-survey.md
- name: run-synthetic-interviews
  slug: cookiy-ai-run-synthetic-interviews
  url: https://artifacts.apis.io/cookiy-ai/skills/cookiy-ai-run-synthetic-interviews.md
slug: cookiy-ai
tags:
- Company
- User Research
- AI Interviews
- Surveys
- Market Research
- Participant Recruitment
- Qualitative Research
- Agent Skills
- AI Agents
website: https://cookiy.ai/
---
